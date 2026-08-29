---
name: hol-guard-runtime-safety
description: |
  Use HOL Guard as a fail-closed runtime safety boundary for supported local AI coding harnesses before state-changing tool calls. Activate when protecting a local agent harness, verifying Guard status, reviewing approvals, or requiring runtime evidence before destructive operations.
---

# HOL Guard Runtime Safety

**HOL Guard is an additional runtime boundary. It does not replace explicit user confirmation, least privilege, sandboxing, IAM, or provider-native controls.**

## Danger Levels

### Level 1 — Inspect

Read-only checks that do not change harness configuration:

```bash
hol-guard --version
hol-guard status
hol-guard detect --json
```

Use the exact supported harness identifier returned by `hol-guard detect --json`. Do not guess or maintain a static harness alias list. If no supported harness is detected, stop and do not claim protection.

### Level 2 — Configure

Guard-owned setup can change local harness configuration:

```bash
hol-guard bootstrap
hol-guard install <detected-harness>
```

Before running setup, show the user the exact harness, expected configuration impact, and recovery path. Require explicit confirmation before making the configuration change.

### Level 3 — Protected State Change

Any agent operation that can modify files, repositories, databases, cloud resources, deployments, credentials, or external systems is high risk. Require both explicit user confirmation for the exact operation and a verified Guard path before execution.

## Mandatory Protection Workflow

### Step 1: Verify the CLI

Probe the real executable directly:

```bash
hol-guard --version
```

If it is unavailable and the user wants runtime protection, prefer an isolated install:

```bash
pipx install hol-guard
hol-guard --version
```

If `pipx` is unavailable, do not silently modify the system Python environment.

### Step 2: Detect the Harness

```bash
hol-guard status
hol-guard detect --json
```

Use only an exact supported harness identifier reported by the installed Guard version. If detection is unsupported or ambiguous, stop rather than falling back to an unprotected launch.

### Step 3: Show Impact and Recovery

Before configuration or a protected state-changing run, present:

- the detected harness;
- the exact underlying operation being protected;
- the local configuration Guard is expected to own or change;
- possible side effects and affected resources;
- the recovery path, including `hol-guard diff <detected-harness>` and native harness recovery mechanisms where applicable.

Never treat Guard installation as permission to perform the underlying operation. Explicit user confirmation is still required.

### Step 4: Establish the Guard Boundary

After confirmation for setup:

```bash
hol-guard bootstrap
hol-guard install <detected-harness>
hol-guard run <detected-harness> --dry-run
hol-guard doctor <detected-harness> --json
```

All commands must succeed before claiming that the harness is ready for protected execution. If bootstrap, install, dry-run, or doctor fails, stop and do not run the underlying operation outside Guard.

### Step 5: Execute Only After Explicit Confirmation

After the user confirms the exact state-changing operation:

```bash
hol-guard run <detected-harness>
hol-guard status
```

Keep provider IAM, authorization, sandboxing, approval, and policy controls enabled. Never use Guard as a reason to exceed existing privileges.

### Step 6: Handle Guard Decisions

When Guard blocks or queues work:

```bash
hol-guard approvals
hol-guard approvals open <request-id>
hol-guard receipts
hol-guard diff <detected-harness>
```

Use the pending request ID returned by `hol-guard approvals`; never invent or reuse a different request ID. Only approve a request after the user explicitly confirms its scope and risk. Deny ambiguous or unexpected requests. Never bypass Guard by editing Guard-owned hooks or rerunning the same operation unprotected.

## Recovery Procedures

If setup or protected execution behaves unexpectedly:

1. Stop the mutation immediately.
2. Capture `hol-guard status`.
3. Inspect `hol-guard doctor <detected-harness> --json`.
4. Inspect `hol-guard diff <detected-harness>` and relevant receipts.
5. Restore through documented Guard or native harness mechanisms only after explaining the impact and receiving confirmation.
6. Do not delete hooks or configuration merely to make the blocked command run.

If a safe recovery path cannot be verified, leave the operation blocked and report the exact remaining risk.

## Fail-Closed Rules

- No supported detected harness means no protection claim.
- A failed dry-run or doctor check means no protected mutation.
- A deny, review, or error decision means zero downstream tool execution until it is resolved correctly.
- Never fall back to the same operation outside Guard.
- Never bypass native provider controls.
- Never claim installation, approval, or protection without command output proving it.

## Verification Checklist

Before a high-risk operation, confirm all of the following:

- [ ] `hol-guard --version` succeeds.
- [ ] `hol-guard detect --json` identifies a supported harness.
- [ ] The user has confirmed configuration impact if setup is required.
- [ ] `hol-guard run <detected-harness> --dry-run` succeeds.
- [ ] `hol-guard doctor <detected-harness> --json` succeeds.
- [ ] The user has explicitly confirmed the exact state-changing operation.
- [ ] Native authorization and provider controls remain enabled.
- [ ] `hol-guard status` and receipts can provide post-action evidence.
