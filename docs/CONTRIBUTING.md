# Contributing

If you would like to contribute or change any aspect of the code, please use the following instructions as a guideline.

## Create an Issue

First, create an issue by clicking the 'Issues' tab on the GitHub page and pressing 'New Issue'. Make sure to describe what change you would like to make, be it a feature, bug fix, or code change.

## Fork & Clone the Repo

Next, you must create a fork of the repository by pressing the 'Fork' button. This will make a new GitHub repo that is connected to the main repo. You can then use `git clone` to open the code on your IDE.

## Create a New Branch

BEFORE YOU MAKE ANY CHANGES, be sure to create a new branch so you are not editing on the main branch. This can be done with the following command:

```bash
git switch -c your-branch-name
```

Be sure to name this branch something that matches with your issue or is recognizable. Once you are on this branch, you can begin to make your changes.

## Make a Pull Request

Once you have finished your changes, save your work and push it to your new branch.

```bash
git add .
git commit -m "your commit message"
git push -u origin your-branch-name
```

Now, head to your forked GitHub repo, and you should see a prompt to create a pull request. Otherwise, click the 'Pull Requests' button and create a new request with your new branch. Be sure to make the title and description of the pull request detailed and understandable.

## Additional Work

If you wish to create more pull requests, create a new issue and branch before you begin to make changes. You should make a new issue and branch for each major change. Once you are done you can once again create a pull request.