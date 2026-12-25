# Contributing

Bug reports and fixes are welcome. This is the organization-wide guide. If a repository has its own
`CONTRIBUTING.md`, follow that one instead.

## What we can take

- **Code:** fixes, accessibility, support for more browsers and devices, tests, and documentation.
- **Not story or art:** we can't accept writing, jokes, characters, rules, pictures, music, or ideas
  for the games themselves. The games are written and published separately, and mixing in other
  people's work makes it unclear who owns what. Please don't include any in an issue or a pull request.

## Before you start

Open an issue first and describe what you want to change and why. Small fixes, such as typos, can go
straight to a pull request. To report a security problem, don't open an issue: follow the
[security policy](SECURITY.md).

## Making a change

1. Fork the repository and create a branch.
2. Make the change. Keep to one change per pull request.
3. Run the checks that the repository's README lists.
4. Commit with `git commit -s`, and open a pull request that explains what changed and why.

A joke that looks like a bug may be a joke. If you aren't sure, ask: we aren't always sure either.

## Sign your commits

Every commit in a pull request must be signed off. Signing off means you agree to the
[Developer Certificate of Origin](https://developercertificate.org/): a short statement that you
wrote the change, or otherwise have the right to submit it under the repository's license. Code
written for an employer may belong to the employer, so check first.

```shell
git commit -s -m "Describe the change"
```

To sign off commits you have already made, run `git rebase --signoff main` and force-push your branch.

## License and conduct

A contribution is licensed under the same terms as the code of the repository it is submitted to.
Everyone taking part is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
