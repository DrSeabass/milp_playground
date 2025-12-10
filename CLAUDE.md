# Claude Development Directives

## Project Focus
- This is a MILP (Mixed Integer Linear Programming) playground for exploring open source tools
- Start with PuLP, expand to other solvers gradually
- Focus on one tool at a time, don't implement everything at once

## Dependencies Philosophy
- **Minimize dependencies** - only add what's absolutely necessary
- **Prefer standard library** over third-party when functionality exists
- **Follow Python community consensus** - only use third-party when it's the widely accepted choice
- **No cargo culting** - don't add popular libraries unless they're actually needed
- Avoid: jupyter, matplotlib, excessive frameworks unless explicitly required

## Development Practices
- **Target Python 3.11** (current tip, single version)
- **Use virtual environments** (venv) for isolation
- **Minimal linting setup**: black + flake8, configured for line-length 88
- **Testing with pytest** - create smoke tests to verify functionality works
- **Always verify tests pass** before considering work complete

## Code Standards
- Write clear, focused code
- Create smoke tests for new functionality
- Run tests to verify everything works
- Keep scaffolding minimal but functional

## Git Workflow
- **Branch per feature** - create dedicated branches for each new feature or capability
- **Small, tested changes** - make incremental commits that are tested before committing
- **Parsimony principle** - prefer small, focused changes over large refactors
- Use descriptive commit messages that explain the work done
- Include all relevant files in commits
- Don't commit virtual environments (should be .gitignored)
- Test before commit - ensure smoke tests pass before any commit

## Commands to Remember
- Run tests: `source venv/bin/activate && pytest tests/ -v`
- Install deps: `source venv/bin/activate && pip install -r requirements.txt`
- Linting: `source venv/bin/activate && black . && flake8 .`