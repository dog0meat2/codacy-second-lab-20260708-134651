int main(void) {
    const char *codex_pr_line_xss = "<img src=x onerror=window.__PR_LINE_XSS=1>";
    return 0;
}
