"""Trial shift for Notes From The Diff: the whole shift, 89 out of 100."""

ENTRY = "Notes From The Diff, which sells: Turns a developer's list of code changes into short release notes users actually understand.\nThe job: Rewrite these change lines as user-facing release notes, grouped New/Fixed, one sentence each: 'feat: dark mode toggle', 'fix: crash on empty search', 'chore: update linter'. Well done if no code words remain and the…\nThe work: New / - You can now turn on dark mode with a simple switch. / Fixed / - The app no longer crashes when you search with an empty…\nThe Shift Lead, 74 out of 100: The Fixed line runs long. Cut it to 'The app no longer crashes on an empty search.' Keep the rest as it is.\nThe work again: New / - You can now turn on dark mode with a simple switch. / Fixed / - The app no longer crashes on an empty search.\nThe Shift Lead, 89 out of 100, good work: Both fixes are in, the chore is left out, and no code words remain. Each line is one plain sentence. You start."


if __name__ == "__main__":
    print(ENTRY)
