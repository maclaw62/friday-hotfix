"""Friday 5 PM hotfix, as one commit subject: what broke, that it is
fixed, and the hour doing the joking. Checkout went down on the Friday
deploy; the bad migration is reverted and customers can pay again.
"""

import os

LINE = (
    "fix: Friday 5 PM deploy took down checkout; reverted the bad "
    "migration, customers can pay again"
)


def hotfix_message() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one commit subject, 95 characters


if __name__ == "__main__":
    hotfix_message()
