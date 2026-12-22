# orderwitness-demo

A tiny Python library whose test suite is used to demonstrate [OrderWitness](https://github.com/professor3333/OrderWitness)
on a repository its owner controls, through its GitHub App.

The CI job runs the tests serially with the OrderWitness recorder loaded, and keeps the recorded test order as the
`orderwitness-events` artifact when the job fails
([how](https://github.com/professor3333/OrderWitness/blob/main/docs/operations/recording-ci.md)). The recorder keeps
node IDs, phases and failure signatures, never test output or values.

```bash
python -m pip install --require-hashes --no-deps -r requirements.txt
python -m pytest
```

Everything here is synthetic code written for the demonstration.

## What happened

Commit `9eb3dc4` added a test that set `DEMO_GREETING_STYLE` and never restored it, so a later test failed in CI though
it passed alone. OrderWitness, through its GitHub App, took the failed run to a finding its independent verifier
signed: the polluter, the victim and the variable. The finding was posted to that commit as a
[neutral, advisory check](https://github.com/professor3333/orderwitness-demo/runs/157718495262), and the test was then
fixed by hand; OrderWitness never changes source. The full record is in the OrderWitness repository, under
[results/github-app-demonstration](https://github.com/professor3333/OrderWitness/tree/main/results/github-app-demonstration).

## License

[Apache-2.0](LICENSE)
