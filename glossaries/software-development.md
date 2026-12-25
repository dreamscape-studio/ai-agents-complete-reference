# Software Development Glossary

Plain-English definitions written for non-specialists. The final column flags the confusion or misuse most worth avoiding.

| Term | Plain-English meaning | Watch out |
|---|---|---|
| API | Defined interface for software to talk to other software | APIs are contracts, breaking them breaks clients |
| Backend | Server-side logic, data and integrations | Users never see it until it fails |
| Bug | A defect causing incorrect behaviour | Not every annoyance is a bug |
| Commit | A saved snapshot of code changes in version control | Small commits are easier to review and revert |
| Deployment | Releasing software to an environment | Deployment is not the same as release to users |
| Frontend | User-facing part of an application | Frontend quality is what users judge |
| Framework | Reusable structure guiding how code is organised | Frameworks impose conventions worth learning |
| Git | Version control system tracking code history | Git is not a backup by itself |
| Library | Reusable code called by your program | Check licences before shipping libraries |
| Merge | Combining branches of code into one | Merge conflicts need human judgement |
| Pull request | Proposal to merge changes with review | Reviews catch defects and spread knowledge |
| Refactoring | Improving code structure without changing behaviour | Refactoring needs tests to stay safe |
| Repository | Storage for code and its history | Secrets must never live in repositories |
| Rollback | Returning to a previous working version | Untested rollbacks fail when needed |
| Stack | Combination of technologies used to build a system | Choose stacks your team can operate |
| Technical debt | Future cost of shortcuts taken today | Some debt is deliberate, all debt accrues interest |
| Test coverage | Proportion of code exercised by tests | High coverage does not prove good tests |
| Unit test | Test of one small piece of behaviour | Unit tests should be fast and isolated |
| Integration test | Test that components work together | Slower but catches wiring faults |
| CI | Continuous integration, automatically building and testing changes | Red builds ignored become noise |
| CD | Continuous delivery or deployment of tested changes | Automation needs guardrails and monitoring |
| Environment | Where software runs, such as staging or production | Staging should resemble production |
| Dependency | External code your software relies on | Dependencies need security updates |
| Open source | Code licensed for use, study and modification | Open source is not automatically free of obligations |
| Algorithm | Step-by-step procedure for solving a problem | Correctness beats cleverness |
| Debugging | Finding and fixing the cause of defects | Reproduce first, then fix |
| Documentation | Written explanation of how software works | Outdated docs mislead more than none |
| Versioning | Numbering releases to signal change size | Semantic versioning communicates compatibility |

*28 terms.*
