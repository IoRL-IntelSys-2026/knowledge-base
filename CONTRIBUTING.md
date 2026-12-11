# Change planning
Do not make pull requests for nontrivial changes such as new
features or rewrites unless they were discussed beforehand.
If you want to make such a change, create an issue first, and
if the change is approved by at least one maintainer, create
a pull request and link it to the issue using [closing keywords](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/using-keywords-in-issues-and-pull-requests "GitHub Docs")
or by simply referencing the issue if the pull request is part of a
series and is not the last.

# Branch names
Branches should have a short name describing the main change.
The name should not include the branch author's name or the
pull request number. Words should be split with dashes (-).
Good examples include `id-off-by-one-fix` and `browser-selection-enum`.

# Pull request lifecycle
Avoid making changes to pull requests marked as ready for review
unless necessary. If you believe that significant changes are
required, convert the pull request to a draft and then add the
changes. This prevents premature reviews and saves the maintainers'
time.

# Descriptions
Pull request names should explain the change in one sentence,
e.g. "Add method `bar` to `my_module.foo`". The pull request
description should provide details for the proposed change,
such as usage examples, potential issues, possible future
work, etc. where appropriate. Avoid writing prose unrelated
to the technical changes, for example, how the proposed
change can improve future codebase maintenance. Such
information can instead be added as an issue linked to
the pull request.
Commit messages should contain a brief description of the
changes that were made in the commit.
