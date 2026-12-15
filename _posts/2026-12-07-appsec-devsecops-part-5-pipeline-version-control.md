---
mermaid: true
title: "Application Security & DevSecOps: Part 5 - The DevOps Pipeline, Version Control and Secret Scanning"
date: 2026-09-28 09:00:00 +0200
categories: [Cyber Security, Application Security]
tags: [appsec, devsecops, pipeline, version-control, git, github, gitlab, secret-scanning, gitleaks, tryhackme, application-security]
description: "What a DevOps pipeline and automation really are, why a team needs source-code storage and version control, Git vs SVN (distributed vs centralized), GitHub vs GitLab, the security questions you must ask about a repository, and why deleting a secret in a new commit does NOT remove it from history — with Gitleaks, history rewriting, and the TryHackMe Intro to Pipeline Automation room."
image:
  path: /assets/images/posts/appsec-devsecops/part-5-cover.png
  alt: "Application Security & DevSecOps Part 5 - The DevOps Pipeline, Version Control and Secret Scanning"
series: "Application Security & DevSecOps"
part: 5
toc: true
---

Part 4 defined DevSecOps and the risks to the *pipeline as a whole*. Now we go to the very first car of that train: **where the code lives**. This part builds the foundations you need before any automation makes sense — what a **pipeline** actually is, why a team needs **source-code storage** and **version control**, the difference between **Git and SVN**, **GitHub vs GitLab**, the **security questions** every repository raises, and one lesson worth the whole article: **deleting a secret in a new commit does not remove it from history.** We close on the **TryHackMe "Intro to Pipeline Automation"** room.

---

## Key Takeaways

- A **pipeline** is the ordered set of stages code passes through from a developer's keyboard to production; **automation** is making those stages run themselves.
- One developer on a laptop is simple. A **team** needs shared, secured **source-code storage** — and that raises concrete security questions.
- **Version control** answers all of them: it tracks every change, supports **branches** for parallel features, and lets you **roll back** to any version.
- **Git is distributed** (every developer holds a full copy); **SVN is centralized** (one server, one shared copy).
- **GitHub** is the biggest hosted provider; **GitLab** is what you run **self-hosted** when the code can't leave your infrastructure.
- **Git keeps every change forever.** A secret committed and then "removed" in a later commit **is still in history** — tools like **Gitleaks** find it. The real fix is **rotate the secret** *and* rewrite history.

---

## What is a pipeline (and automation)?

A **DevOps pipeline** is the whole journey of your software — from the first line a developer types to the running application a user opens — broken into **ordered stages** and wired together. Part 4's "train cars" image applies: each car is a stage, and code passes through them in order.

**Automation** is the idea that those stages should run **themselves** — on every change, without a human clicking through them. Automated building, automated testing, automated security checks. Before we can automate *security* into a pipeline, we need the piece every pipeline starts with: a place to put the code.

```mermaid
flowchart LR
    DEV["Developer<br/>writes code"] --> VC["Version control<br/>(the repository)"]
    VC --> BUILD["Build"]
    BUILD --> TEST["Test<br/>(incl. security)"]
    TEST --> DEPLOY["Deploy"]
    DEPLOY --> MON["Monitor"]
    MON -. "feedback" .-> DEV
```

This part is entirely about that **first box** — the repository — because getting it wrong undermines everything downstream.

---

## Why does a team need source-code storage?

Writing code alone on your laptop is simple: it sits on disk, antivirus running, nobody else touching it. Now add a second developer. Then five, ten, fifty — all writing code for the same product. **Where does the code live now?**

A single laptop clearly won't do. A team needs:

1. **A repository** — one shared place to store the code.
2. **That repository secured** — because it's now the crown jewels, internet-adjacent and multi-user.

Put fifty developers on one shared store and the questions write themselves:

```mermaid
flowchart TD
    REPO[("Shared code repository")]
    Q1["Access control:<br/>does everyone have full access?"] --> REPO
    Q2["Change tracking:<br/>who changed what, when?"] --> REPO
    Q3["Tool integration:<br/>VS Code, Eclipse, PyCharm..."] --> REPO
    Q4["Multiple versions:<br/>v1.0, v1.1, v2.0..."] --> REPO
    Q5["Hosting:<br/>internal, cloud, or third party?"] --> REPO
```

- **Access control.** Not everyone should have full rights. Each person needs **scoped permissions** so nobody can delete a colleague's work — or the `master` branch, or the whole repo.
- **Change tracking.** If you edit a file in the morning and someone else edits the same file, your work must not vanish. You need an exact record of **what changed, by whom**.
- **Tool integration.** One developer uses VS Code, another Eclipse, another PyCharm. The store must integrate with all of them.
- **Multiple versions.** A product moves from v1.0 → v1.1 → v2.0. The store must distinguish and manage those versions.
- **Hosting.** Internal, on the cloud, or via a third-party vendor? A real decision with privacy and compliance consequences.

The answer to *all five* is one concept.

---

## What does version control give you?

**Version control** means keeping **multiple versions of the same code** and being able to **control and differentiate** between them. Two reasons a team can't live without it:

**1 — New features in parallel.** Building a mobile app, you ship features continuously — a new one most weeks. Each feature gets its **own branch**, worked on in isolation, then **merged** back into the main code when it's done. No feature-in-progress destabilises the others.

**2 — Multiple team members.** You're not alone. You need to **track every change**, see **which versions exist**, and tell them apart — so you can **roll back** to a known-good old version, move forward to a new one, or edit a specific feature at will. Version control gives you **complete visibility** over all the code and its history.

```mermaid
flowchart LR
    M0["main<br/>v1.0"] --> M1["main<br/>v1.1"]
    M1 --> M2["main<br/>v1.2"]
    M0 -.->|"branch"| L1["feature-login<br/>add form"]
    L1 --> L2["feature-login<br/>validate"]
    L2 -.->|"merge"| M1
    M0 -.->|"branch"| C1["feature-cart<br/>cart model"]
    C1 -.->|"merge"| M2
```

Each branch is a safe sandbox off `main`; `main` only moves forward when the feature work is reviewed and merged back. Rolling back is just checking out an earlier commit or tag.

### Which branching strategy should you use?

*How* teams use branches is itself a design decision, with security consequences — mainly around **how long code lives unreviewed** before it reaches `main`:

| Strategy | How it works | Trade-off |
| --- | --- | --- |
| **Git Flow** | long-lived `develop`, `release`, `hotfix` branches | structured, but long-lived branches drift and merge painfully |
| **GitHub Flow** | short feature branches off `main`, merge via PR | simple; **review gate on every PR** |
| **Trunk-based** | tiny, very short-lived branches; merge to `main` daily | fastest feedback; pairs best with strong CI and feature flags |

Modern DevSecOps leans **trunk-based** or **GitHub Flow**: small, frequently-merged changes are *easier to review* — and a security check that runs on every small PR (SAST, secret scan) catches problems while they're cheap. A six-week feature branch is a six-week blind spot.

---

## Git vs SVN: what's the difference?

The two best-known version-control systems are **Git** and **SVN (Subversion)**. The core difference is **where the code lives**:

| | Git | SVN (Subversion) |
| --- | --- | --- |
| Model | **Distributed** | **Centralized** |
| Each developer holds | a **full local copy** of the repo + history | a **working copy** only |
| Works offline? | yes — commit, branch, diff locally | limited — the server is the source of truth |
| Branching | cheap and routine | heavier |
| History | full history on every clone | lives on the central server |

**Distributed (Git):** every developer gets a **complete copy** of the code and its history locally. You can pull `main`, see the whole application, branch, commit and diff — all offline — then sync with the shared remote.

**Centralized (SVN):** there is **one central server**, and everyone edits against it; you check out a working copy rather than the whole history.

```mermaid
flowchart TD
    subgraph SVNG["SVN — centralized"]
      C["Central server<br/>(the only full copy)"]
      D1["Dev A<br/>working copy"] <--> C
      D2["Dev B<br/>working copy"] <--> C
      D3["Dev C<br/>working copy"] <--> C
    end
    subgraph GITG["Git — distributed"]
      R["Shared remote<br/>(GitHub / GitLab)"]
      G1["Dev A<br/>FULL local repo"] <--> R
      G2["Dev B<br/>FULL local repo"] <--> R
      G3["Dev C<br/>FULL local repo"] <--> R
    end
```

Git's distributed model is why it won: it is fast, works offline, makes branching trivial, and has no single point of failure for day-to-day work.

---

## GitHub vs GitLab: which should you use?

Git is the *system*; you still need somewhere to **host** the shared remote.

- **GitHub** is the largest Git host on the internet. Create a repository **public** (a tool to share with the world) or **private** (a company's code). It's the default choice for most.
- **GitLab** uses Git too, but you can **self-host it inside your own infrastructure** — the answer when a company's code **must not leave the premises** for privacy or compliance reasons.

| | GitHub | GitLab |
| --- | --- | --- |
| Primary model | SaaS (cloud-hosted) | **self-hosted** (also offers SaaS) |
| Best when | public projects, teams happy in the cloud | code must stay **on-prem** / air-gapped |
| Git underneath | yes | yes |
| Built-in CI/CD | GitHub Actions | GitLab CI |

> **The security trade-off is control vs. convenience.** GitHub gives you a managed, hardened platform but your code lives on someone else's servers. Self-hosted GitLab keeps the code inside your walls but makes *you* responsible for patching, access control and backups. Neither is "more secure" by default — it depends on which risks you can manage better.
{: .prompt-tip }

---

## What are the security concerns of a Git repository?

Whether hosted or internet-facing, a repository raises three recurring threats:

- **Authentication.** If an attacker compromises **one developer's account**, they get access to the code. Weak or shared credentials on the repo are a direct path in. Defence: **MFA**, SSO, strong auth on every account.
- **Access control.** A developer who **leaves the company** but keeps **admin permissions** could delete the entire codebase. Defence: **least privilege**, prompt de-provisioning, and continuous review of who has what.
- **Secrets in history.** A developer accidentally commits a **database username and password** (or an API key), realises the mistake, and commits a "fix" that removes it. The current code looks clean — **but the secret is still in the Git history.**

That last one is the big one, and it deserves its own section.

---

## The Secret-in-History Trap

**Git stores every change a developer ever makes.** Removing a secret in a *new* commit changes only the **latest** state — the old commit that introduced the secret is still sitting in history, one `git log -p` away.

### Why — a quick look at what Git stores

This isn't a bug; it's how Git is designed. Git doesn't store "diffs" you can cleanly undo — it stores a chain of **immutable commits**, each a full snapshot, identified by a hash of its contents. A new commit that deletes a file doesn't *erase* anything — it just adds a newer snapshot on top. Every older snapshot (and the file it held) is still reachable.

```mermaid
flowchart LR
    C1["Commit 1a2b3c4<br/>config.env = SECRET"] --> C2["Commit 7d8e9f0<br/>config.env deleted"]
    C2 --> C3["Commit 9a0b1c2<br/>more work"]
    C1 -. "snapshot still<br/>reachable forever" .-> KEEP["git show 1a2b3c4<br/>recovers the secret"]
```

Because each commit is immutable and content-addressed, the only way to *truly* remove data is to **rewrite history** — build a new chain of commits without it, which changes every downstream hash. That's why "just delete it" never works, and why the fix below is more involved.

```mermaid
sequenceDiagram
    participant D as Developer
    participant R as Git repository
    participant A as Attacker / Gitleaks
    D->>R: commit #1 — accidentally adds db password
    D->>R: commit #2 — "oops, remove the password"
    Note over R: HEAD is clean...<br/>but commit #1 still holds the secret
    A->>R: git log -p / Gitleaks scans ALL history
    R-->>A: recovers the password from commit #1
```

Here is exactly how the secret survives a naive "fix":

```bash
# The mistake
echo 'DB_PASSWORD=S3cr3t!' > config.env
git add config.env && git commit -m "add config"

# The (insufficient) fix
git rm config.env && git commit -m "remove secret config"

# The secret is STILL recoverable from history:
git log -p | grep -A2 DB_PASSWORD        # there it is, in commit #1
git show HEAD~1:config.env               # prints the old file verbatim
```

Watch it happen — the "fix" commit looks successful, yet the password is one command away:

![Terminal: a developer commits a secret, removes it in a second commit, and git log -p plus git show still recover it from history](/assets/images/posts/appsec-devsecops/part-5-secret-history.png)
_The secret survives the "fix": `git log -p` and `git show HEAD~1` pull the password straight out of the original commit, even though the latest tree is clean._

> **This is not hypothetical.** In the **2016 Uber breach**, attackers found **AWS access keys committed to a private GitHub repository** and used them to reach an S3 datastore holding the personal data of **57 million** riders and drivers. "Private" didn't help — once a credential is in history, anyone who gets the repo gets the key. Treat every committed secret as public.
{: .prompt-warning }

### Finding it: Gitleaks

**[Gitleaks](https://github.com/gitleaks/gitleaks)** scans the **entire version history** of any repository for secrets — passwords, API keys, tokens — not just the current files. It's exactly what an attacker runs after cloning a leaked repo, which is why *you* should run it first, in CI.

```bash
# Scan the full history of a repo for secrets
gitleaks detect --source . --verbose

# Example finding
#   Finding:     DB_PASSWORD=S3cr3t!
#   Secret:      S3cr3t!
#   Commit:      3f9a1c2  (the ORIGINAL commit, not HEAD)
#   File:        config.env
#   Rule:        generic-api-key
```

![Terminal: gitleaks detect reporting a leaked DB_PASSWORD found in the original commit, not HEAD](/assets/images/posts/appsec-devsecops/part-5-gitleaks.png)
_Gitleaks walks every commit and reports the finding against the **original** commit `1a2b3c4` — not `HEAD`. This is exactly what an attacker runs on a cloned repo, so run it first, in CI._

### Fixing it properly

Two steps, in this order — and the first matters more than the second:

1. **Rotate the secret.** Assume it's already compromised: change the password / revoke the key **immediately**. Once a secret has been pushed, scrubbing history is damage control, not a cure — anyone could already have cloned it.
2. **Rewrite history** to purge the secret from every commit, using `git filter-repo` (or BFG):

```bash
# Remove a file from ALL history (then force-push; coordinate with the team)
git filter-repo --path config.env --invert-paths

# Or redact a specific string everywhere it ever appeared
git filter-repo --replace-text <(echo 'S3cr3t!==>REMOVED')
```

### Preventing it: shift the scan left

Don't rely on catching it after the push. Block the secret at the **commit** with a pre-commit hook, and scan again in **CI**:

```yaml
# .pre-commit-config.yaml — reject commits that contain secrets, locally
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.18.0
    hooks:
      - id: gitleaks
```

```yaml
# CI gate — fail the build if any secret reaches the repo
name: secret-scan
on: [push, pull_request]
jobs:
  gitleaks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }     # full history, so old secrets are caught too
      - uses: gitleaks/gitleaks-action@v2
```

> **The order is everything.** Rotate first, purge second, prevent always. A beautifully rewritten history around a secret you never rotated is a false sense of safety — treat every pushed secret as burned.
{: .prompt-warning }

### Keep secrets out in the first place

Two cheap habits stop most leaks before they start — ignore secret files, and keep real values outside the repo entirely:

```bash
# .gitignore — never let these get staged
.env
*.pem
*.key
config.env
secrets/
```

```python
# Read secrets from the environment / a secrets manager, never from code
import os
DB_PASSWORD = os.environ["DB_PASSWORD"]     # injected at runtime, not committed
```

Commit a `.env.example` with **blank** placeholders so teammates know which variables exist, and keep the real `.env` untracked.

---

## How do you harden the repository?

Secrets are the sharpest edge, but the two other threats — **authentication** and **access control** — need controls too. On GitHub/GitLab, the three highest-value ones are:

| You want to… | Turn on | Where it lives | What it stops |
| --- | --- | --- | --- |
| Block direct pushes to production code | **Branch protection** on `main` (require PR review, passing checks, linear history) | repo settings → branches | insufficient flow control (CICD-SEC-1) |
| Force the right reviewers on sensitive paths | **CODEOWNERS** | `.github/CODEOWNERS` | unreviewed changes to auth, crypto, CI |
| Prove who authored a commit | **Signed commits** (GPG/SSH) | `git config commit.gpgsign` | forged authorship / impersonation |
| Stop a stolen password alone from getting in | **MFA enforced org-wide** | org security settings | weak/compromised credentials (CICD-SEC-2) |
| Keep ex-staff from deleting the repo | **Least privilege + prompt de-provisioning** | org member/role admin | over-broad access (CICD-SEC-2) |


- **Branch protection on `main`.** Require pull-request review, passing status checks and a linear history before anything merges. This is the technical form of the "insufficient flow control" risk from Part 4 — *no direct pushes to production code*.
- **CODEOWNERS.** Require the right people to approve changes to sensitive paths (auth, crypto, CI config).
- **Signed commits.** Prove *who* actually authored a commit, so an attacker can't forge a trusted name.

```
# .github/CODEOWNERS — security team must approve these paths
/auth/            @org/appsec
/.github/workflows/   @org/appsec
*.tf              @org/platform
```

```bash
# Sign your commits so authorship is verifiable (GPG or SSH signing)
git config --global commit.gpgsign true
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub
git commit -m "add login validation"   # now shows "Verified" on GitHub
```

Pair these with **MFA enforced org-wide**, **least-privilege roles**, and **prompt de-provisioning** when someone leaves, and the repository stops being a soft target.

> **Map it back to Part 4's risks.** Branch protection = flow control (CICD-SEC-1); MFA + least privilege + de-provisioning = identity and access management (CICD-SEC-2); secret scanning and rotation = credential hygiene (CICD-SEC-6). The repository is where three of the top CI/CD risks are won or lost.
{: .prompt-tip }

---

## Hands-On: TryHackMe "Intro to Pipeline Automation"

The practical anchor for this lecture is the **[Intro to Pipeline Automation](https://tryhackme.com/room/introtopipelineautomation)** room — the third room in TryHackMe's **DevSecOps** track. It walks through the same fundamentals: source-code storage, version control, dependency management, testing, continuous integration and environments.

The three fundamentals questions map straight onto what we covered:

| Question | Answer | Why |
| --- | --- | --- |
| Largest online Git provider? | **Github** | the biggest hosted Git platform |
| Product to host your **own** Git server? | **Gitlab** | self-hosted, code stays on-prem |
| Tool to scan a repo for sensitive information? | **GittyLeaks** | the tool the room uses to scan full history |

> **Tool-name note.** The room's accepted answer is **GittyLeaks** ([kootenpv/gittyleaks](https://github.com/kootenpv/gittyleaks)). The tool I teach above, **Gitleaks** ([gitleaks/gitleaks](https://github.com/gitleaks/gitleaks)), is the more popular, actively-maintained equivalent — same job, different project. For the room, answer **GittyLeaks**.
{: .prompt-tip }

> **Want the whole room solved?** I wrote a complete, task-by-task walkthrough of every section and question: **[TryHackMe: Intro to Pipeline Automation — Complete Walkthrough](/posts/tryhackme-intro-to-pipeline-automation-walkthrough/)**.
{: .prompt-info }

---

## Good Practice and Common Pitfalls

- **Treat the repository as a production asset.** It's multi-user and often internet-adjacent — secure it like one: MFA, least privilege, prompt de-provisioning.
- **Never commit secrets.** Use environment variables and a secrets manager; keep `.env`, keys and credentials out of Git with `.gitignore` *and* a pre-commit scanner.
- **Assume a pushed secret is already leaked.** Rotate first, rewrite history second.
- **Scan history, not just HEAD.** Gitleaks in CI with full `fetch-depth` catches the secret an old commit still holds.
- **Branch per feature, review before merge.** Parallel work with change tracking is the whole point of version control.
- **Pick hosting by risk.** GitHub for convenience and managed hardening; self-hosted GitLab when the code genuinely can't leave your infrastructure.

---

## Hands-On Practice

- Solve **[Intro to Pipeline Automation](https://tryhackme.com/room/introtopipelineautomation)** on TryHackMe end to end.
- In a throwaway repo, commit a fake secret, remove it in a later commit, then recover it with `git log -p` and `gitleaks detect` — prove the trap to yourself.
- Purge that secret with `git filter-repo --invert-paths` and confirm Gitleaks comes back clean.
- Add the **Gitleaks pre-commit hook** and the **CI action** above, and watch a seeded secret get blocked before it ever lands.

---

## Frequently Asked Questions

**If I delete a secret in a new commit, is it gone?**  
No. Git stores every snapshot forever, so the original commit still holds the secret — `git log -p` or Gitleaks pulls it straight back out. The only real fix is to **rotate the secret** and then **rewrite history** with `git filter-repo`.

**Which matters more: rotating the secret or scrubbing history?**  
Rotating. Once a secret has been pushed, assume someone already cloned it. Rewriting history is damage control; changing the password or revoking the key is the actual cure. Rotate first, purge second.

**Is a "private" repository safe for secrets?**  
No. Private only controls who can clone it today — it does nothing once a credential is in history and the repo is cloned, leaked or its access widened. The 2016 Uber breach started with AWS keys in a *private* GitHub repo. Treat every committed secret as public.

**Git or SVN for a new project?**  
Git, in almost every case. Its distributed model gives every developer a full offline copy, makes branching cheap, and removes the single point of failure SVN's central server creates — which is why the whole DevSecOps toolchain is built around it.

**GitHub or self-hosted GitLab?**  
Pick by risk, not by brand. GitHub gives you a managed, hardened platform but your code sits on someone else's servers; self-hosted GitLab keeps code inside your walls but makes you responsible for patching, access control and backups. Choose the one whose risks you can manage better.

---

## Related

- **[Part 4: DevSecOps and the CI/CD Pipeline](/posts/appsec-devsecops-part-4-devsecops-cicd/)** — the pipeline-wide risks this repository hardening maps back to (flow control, IAM, credential hygiene).
- **[Part 6: Dependency Management](/posts/appsec-devsecops-part-6-dependency-management/)** — the next pipeline stage: the third-party code that makes up most of your application.
- **[TryHackMe: Intro to Pipeline Automation — Complete Walkthrough](/posts/tryhackme-intro-to-pipeline-automation-walkthrough/)** — the room from this part, solved task by task.
- **[OWASP Cheat Sheet: Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)** — authoritative guidance on keeping secrets out of code.

---

## References

* [Gitleaks — scan git repos for secrets](https://github.com/gitleaks/gitleaks)
* [git-filter-repo — rewrite history to purge data](https://github.com/newren/git-filter-repo)
* [GitHub Docs: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
* [Pro Git book — Version Control & Git Basics](https://git-scm.com/book/en/v2)
* [Git vs SVN (Atlassian: centralized vs distributed)](https://www.atlassian.com/git/tutorials/comparing-workflows)
* [OWASP Cheat Sheet: Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
* [NIST SP 800-218 (SSDF): protect code integrity](https://csrc.nist.gov/pubs/sp/800/218/final)
* [TryHackMe: Intro to Pipeline Automation (DevSecOps track)](https://tryhackme.com/room/introtopipelineautomation)

---

Next up, **[Part 6: Dependency Management](/posts/appsec-devsecops-part-6-dependency-management/)** — the third-party code that makes up most of your application, how it gets pulled in, and how it becomes your weakest link (SCA, SBOM, dependency confusion).
