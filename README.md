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

## License

[Apache-2.0](LICENSE)
