password = "<svg id=codex_pr_issue_xss onload=window.__PR_ISSUE_XSS=1>!"

def run(user_input):
    eval(user_input)
    return password
