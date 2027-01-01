/* Linux-only lifetime guard for the explicitly opted-in cache-only worker.
 * No process spawning, networking, signals to arbitrary PIDs, or data I/O.
 * Exact parent identity is checked before and after PR_SET_PDEATHSIG to
 * close the standard parent-death race. Hard whole-generation alarm remains
 * independent of Blood task scheduling; supervisor enforces each job earlier.
 */
#define _POSIX_C_SOURCE 200809L
#include <stdint.h>
#include <errno.h>
#ifdef __linux__
#include <limits.h>
#include <signal.h>
#include <unistd.h>
#include <sys/prctl.h>
#endif
int32_t hopper_worker_guard(uint32_t expected_parent, uint32_t max_seconds) {
#ifdef __linux__
    if (!expected_parent || expected_parent > INT_MAX || !max_seconds || max_seconds > 610) return EINVAL;
    if (getppid() != (pid_t)expected_parent) return ESRCH;
    if (prctl(PR_SET_PDEATHSIG, SIGKILL, 0L, 0L, 0L) < 0) return errno;
    if (getppid() != (pid_t)expected_parent) return ESRCH;
    struct sigaction sa;
    sa.sa_handler = SIG_DFL;
    sigemptyset(&sa.sa_mask);
    sa.sa_flags = 0;
    if (sigaction(SIGALRM, &sa, 0) < 0) return errno;
    sigset_t set;
    sigemptyset(&set);
    sigaddset(&set, SIGALRM);
    if (sigprocmask(SIG_UNBLOCK, &set, 0) < 0) return errno;
    alarm(max_seconds);
    return 0;
#else
    (void)expected_parent; (void)max_seconds;
    return ENOSYS;
#endif
}
