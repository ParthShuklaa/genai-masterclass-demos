# Publish a session

1. Create `modules/mXX-topic/sessions/YYYY-MM-DD-session-name/` and copy the [session template](templates/session-readme.md) to its README.
2. Add runnable materials under `demos/`. Add learner starters, synthetic data, expected outputs, and tests as applicable. Keep setup instructions close to the demo.
3. Verify commands, expected results, and links. Review staged files for secrets, participant information, and assets without public distribution permission.
4. Update the module README and course map. Commit and push to the course remote, then verify the public session link while signed out.

## Licensing of contributions

By contributing, you agree that code you add is licensed under [MIT](LICENSE) and that course content (notes, labs, datasets, slides) is licensed under [CC BY 4.0](LICENSE-CONTENT.md). Use only synthetic data, and never commit API keys: copy `.env.example` to `.env` locally instead.
