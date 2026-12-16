# Git guide

The assignment asks for a remote repository called **ProjectRobot2_2026**, one branch per role, a merge into `main`, and branches that are not deleted.

**Single-person project:** the same person acts as Product Owner, Scrum Master and Developer. Keep the three role branches and commit under each role; the branch history still shows the three roles.

## First push

```powershell
cd ProjectRobot2_2026
git init
git branch -M main
git add .
git commit -m "chore: import project files"
git remote add origin https://github.com/<your-account>/ProjectRobot2_2026.git
git push -u origin main
```

## Role branches

Create each branch from `main`, make at least one real commit on it, then merge it back.

```powershell
# Product Owner: backlog, acceptance criteria, reports
git switch -c product-owner
# edit reports/ and README.md, then:
git add .
git commit -m "docs: product backlog and acceptance criteria"

# Scrum Master: sprint plan and burndown
git switch main
git switch -c scrum-master
# edit agile/ProjectRobot2_Agile_Task_Board.xlsx
git add .
git commit -m "docs: sprint plan and burndown chart"

# Developer: code and figures
git switch main
git switch -c developer
# edit code/, figures/
git add .
git commit -m "feat: face recognition and salted hash"
```

## Merges and tags

```powershell
git switch main
git merge --no-ff product-owner -m "merge: product-owner"
git merge --no-ff scrum-master -m "merge: scrum-master"
git merge --no-ff developer -m "merge: developer"
git tag sprint-1
git tag sprint-2
git tag sprint-3
git tag v1.0
git push origin main
git push origin product-owner scrum-master developer
git push --tags
```

Do **not** delete the branches after merging. Take the `git log --graph --oneline --all` screenshot only after the merges so that it shows all branches.

## Commit messages

Use a short prefix: `feat:` (new function), `fix:` (bug), `docs:` (report or README), `test:` (test data and results).
