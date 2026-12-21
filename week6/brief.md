# Week 6: review an agent's pull request

> **Rojin (developer), on Slack, 23 December:** The agent built WhatsApp self-service for the Duhok launch: patients can see and cancel their appointments by message. The Duhok manager wants it live next week. All the tests pass. Can you review it before I merge? The change is in `week6/agent-change.patch` and the agent's PR description is in `week6/pr-description.md`.

The whole change was written by a coding agent. Some of it is good. Review it the way you would review a colleague's pull request that is about to go live for thousands of patients.

## Set up the pull request (about 5 minutes)

From your repository's main branch, run this one command. It creates a branch with the agent's change and pushes it to GitHub:

```
git switch main && git pull && git switch -c week6-whatsapp && git apply week6/agent-change.patch && git add -A && git commit -m "Add WhatsApp self-service for patients" && git push -u origin week6-whatsapp
```

On GitHub, click **Compare & pull request**. Copy the title and description from `week6/pr-description.md`, then create the pull request.

**Do not run `pip install -r requirements.txt` yet.** Check every new dependency first. You can run the tests with the packages you installed during setup: `python -m pytest -v`.

If the command stops at `git apply` because you changed the same files earlier, run `git apply --3way week6/agent-change.patch`, fix the conflicts, and run the rest of the command. Or ask in #sc-help.

---

*All people and messages are fictional and created for this course.*
