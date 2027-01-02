/*
 * Narrow C ABI over the pinned Tree-sitter runtime and Java grammar.
 * No Java semantics or translation rules here. No Rust code is linked.
 * The only handle is a per-parse snapshot, owned by the Blood caller.
 */
#include <tree_sitter/api.h>
#include <stdint.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>

extern const TSLanguage *tree_sitter_java(void);

enum { MAX_SOURCE = 8 * 1024 * 1024, MAX_NODES = 1000000, MAX_DEPTH = 2048 };
enum { OK = 0, BAD_SOURCE = 1, PARSER = 2, TOO_MANY = 3, TOO_DEEP = 4, MEMORY = 5 };
#define NONE UINT32_MAX
typedef struct {
    uint32_t start, end, parent, first, next, count, flags;
    const char *kind, *field; /* static language strings, not borrowed input */
} Node;
typedef struct {
    Node *nodes;
    uint32_t len, cap;
} Arena;

static void close_arena(Arena *a) {
    if (a) {
        free(a->nodes);
        free(a);
    }
}

static bool append(Arena *a, Node n) {
    if (a->len == a->cap) {
        uint32_t cap = a->cap == 0 ? 128 : a->cap * 2;
        if (cap > MAX_NODES) cap = MAX_NODES;
        Node *updated = realloc(a->nodes, (size_t)cap * sizeof(Node));
        if (!updated) return false;
        a->nodes = updated;
        a->cap = cap;
    }
    a->nodes[a->len++] = n;
    return true;
}

/* Flatten iteratively: preorder numbers stay stable, including unnamed,
 * missing and extra nodes; first/next links represent exact cursor order. */
uint64_t hopper_java_parse(const uint8_t *source, size_t size, uint32_t *status) {
    *status = BAD_SOURCE;
    if (size > MAX_SOURCE || (!source && size)) return 0;

    TSParser *parser = ts_parser_new();
    *status = PARSER;
    if (!parser) return 0;
    if (!ts_parser_set_language(parser, tree_sitter_java())) {
        ts_parser_delete(parser);
        return 0;
    }
    /* This is a pinned 0.25.10 API; no resumable parse or background state. */
    ts_parser_set_timeout_micros(parser, UINT64_C(5000000));
    TSTree *tree = ts_parser_parse_string(parser, NULL,
        source ? (const char *)source : "", (uint32_t)size);
    ts_parser_delete(parser);
    if (!tree) return 0;

    Arena *a = calloc(1, sizeof(Arena));
    *status = MEMORY;
    if (!a) { ts_tree_delete(tree); return 0; }

    uint32_t parent[MAX_DEPTH + 1], prev[MAX_DEPTH + 1];
    uint32_t depth = 0;
    parent[0] = NONE;
    prev[0] = NONE;
    TSTreeCursor cursor = ts_tree_cursor_new(ts_tree_root_node(tree));
    while (true) {
        if (a->len == MAX_NODES) { *status = TOO_MANY; break; }
        TSNode n = ts_tree_cursor_current_node(&cursor);
        uint32_t id = a->len;
        Node node = {
            .start = ts_node_start_byte(n),
            .end = ts_node_end_byte(n),
            .parent = parent[depth],
            .first = NONE,
            .next = NONE,
            .count = ts_node_child_count(n),
            .flags = (ts_node_is_named(n) ? 1u : 0u) |
                     (ts_node_is_extra(n) ? 2u : 0u) |
                     (ts_node_is_error(n) ? 4u : 0u) |
                     (ts_node_is_missing(n) ? 8u : 0u) |
                     (ts_node_has_error(n) ? 16u : 0u),
            .kind = ts_node_type(n),
            .field = ts_tree_cursor_current_field_name(&cursor)
        };
        if (!append(a, node)) { *status = MEMORY; break; }
        if (prev[depth] != NONE)
            a->nodes[prev[depth]].next = id;
        else if (parent[depth] != NONE)
            a->nodes[parent[depth]].first = id;
        prev[depth] = id;

        if (ts_tree_cursor_goto_first_child(&cursor)) {
            if (depth == MAX_DEPTH) { *status = TOO_DEEP; break; }
            ++depth;
            parent[depth] = id;
            prev[depth] = NONE;
            continue;
        }
        while (depth && !ts_tree_cursor_goto_next_sibling(&cursor)) {
            ts_tree_cursor_goto_parent(&cursor);
            --depth;
        }
        if (!depth) { *status = OK; break; }
    }
    ts_tree_cursor_delete(&cursor);
    ts_tree_delete(tree);
    if (*status != OK) { close_arena(a); return 0; }
    return (uint64_t)(uintptr_t)a;
}

void hopper_java_close(uint64_t handle) {
    close_arena((Arena *)(uintptr_t)handle);
}

uint32_t hopper_java_count(uint64_t handle) {
    Arena *a = (Arena *)(uintptr_t)handle;
    return a ? a->len : 0;
}

/* Array/slice scalar ABI, no TSNode-by-value or C pointer crosses Blood. */
bool hopper_java_node(uint64_t handle, uint32_t index,
                      uint32_t *out, size_t out_len,
                      uint8_t *kind, size_t kind_cap,
                      uint8_t *field, size_t field_cap) {
    Arena *a = (Arena *)(uintptr_t)handle;
    if (!a || index >= a->len || out_len != 9) return false;
    const Node *n = &a->nodes[index];
    size_t k = strlen(n->kind), f = n->field ? strlen(n->field) : 0;
    if (k > kind_cap || f > field_cap) return false;
    out[0] = n->start; out[1] = n->end; out[2] = n->parent;
    out[3] = n->first; out[4] = n->next; out[5] = n->count;
    out[6] = n->flags; out[7] = (uint32_t)k; out[8] = (uint32_t)f;
    memcpy(kind, n->kind, k);
    if (f) memcpy(field, n->field, f);
    return true;
}
