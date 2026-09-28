# Contributing Guidelines

This document explains how to contribute to the Graduation Project Documentation repository.

## 1. General Rules

* Do not work directly on `main` unless the change is a general repository change approved by the team.
* Create a separate branch for each task or change.
* Always create your branch from the latest `main`.
* Keep commits small, clear, and related to one task.
* Do not modify or delete another team member's documentation without discussing it with the team.
* Keep documentation clear, consistent, and organized.

---

## 2. Before Starting Any Work

Always make sure your local `main` branch is up to date:

```bash
git switch main
git pull origin main
```

---

## 3. Create a New Branch

Create a branch based on the type or purpose of your work.

For example:

```bash
git switch -c docs/<branch-name>
```

Examples:

```bash
git switch -c docs/system-requirements
git switch -c docs/architecture
git switch -c docs/update-project-description
```

For other types of work, use an appropriate prefix:

```text
docs/      Documentation changes
feat/      New functionality
fix/       Bug fixes
refactor/  Restructuring
chore/     Maintenance
```

---

## 4. Add or Update Files

Create or modify the required files according to the repository structure.

Before committing, make sure that:

* The file is in the correct folder.
* The content is relevant to the task.
* The formatting is consistent with the rest of the repository.
* No unnecessary files are included.
* Existing documentation is not accidentally overwritten or deleted.

---

## 5. Commit Changes

Add only the files related to your work:

```bash
git add <file-path>
```

Then create a clear commit:

```bash
git commit -m "<type>: <description>"
```

### Commit Message Format

Use:

```text
type: description
```

Common types:

```text
docs:      Documentation changes
feat:      New functionality
fix:       Fixes
refactor:  Restructuring
chore:     Maintenance
```

Examples:

```bash
git commit -m "docs: add system requirements"
git commit -m "docs: update project description"
git commit -m "docs: add architecture documentation"
```

---

## 6. Push the Branch

For the first push:

```bash
git push -u origin <branch-name>
```

For example:

```bash
git push -u origin docs/system-requirements
```

After the first push, you can use:

```bash
git push
```

---

## 7. Create a Pull Request

After pushing your branch:

1. Open the repository on GitHub.
2. Create a Pull Request.
3. Set the target branch to `main`.
4. Add a clear title and description.
5. Request a review from the relevant team member.
6. Merge the Pull Request after approval.

Example:

```text
docs/system-requirements → main
```

---

## 8. After the Pull Request Is Merged

Update your local `main`:

```bash
git switch main
git pull origin main
```

If the branch is no longer needed, delete it locally:

```bash
git branch -d <branch-name>
```

You can also delete the remote branch:

```bash
git push origin --delete <branch-name>
```

---

## 9. Complete Workflow

For a typical contribution, follow this workflow:

```text
main
  ↓
Update local main
  ↓
Create a new branch
  ↓
Add / Edit files
  ↓
git add
  ↓
git commit
  ↓
git push
  ↓
Create Pull Request
  ↓
Review
  ↓
Merge into main
  ↓
Update local main
  ↓
Delete old branch
```

---

## 10. Important

Never use:

```bash
git push --force
```

on shared branches such as `main` unless the team explicitly agrees to it.

Always keep `main` stable and use branches for your work.
