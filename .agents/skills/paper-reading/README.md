# Paper Reading Skill — runtime package

This lightweight package contains the skill instructions, references, quality gates, renderer, initializer, and a synthetic smoke fixture. Public reading examples remain in the [source repository](https://github.com/xiaofengShi/paper-reading-skill) and [gallery](https://xiaofengshi.github.io/paper-reading-skill/).

Use Node.js 20 or newer. In this directory:

```bash
npm ci
npm run doctor
node scripts/init-reading.cjs --help
```

Install this whole directory as paper-reading in your agent's skills directory, then start a new agent session. Give the agent a complete PDF or accessible paper URL and ask it to use paper-reading. The initializer creates unfinished inputs; the doctor checks rendering. Neither command performs or verifies a scientific deep read.

Contributor and gallery links may open the full repository online. manifest.json records the byte size and SHA-256 of each packaged file. Dependencies are installed separately with the included lockfile.
