# Setup and rescue

## Preparing the computer

This is where beginners give up most often. Do it with them, one step at a time, and confirm each step worked before the next.

1. Find out the operating system and whether you can run commands yourself.
2. Check what exists before installing:

| Need | Check | When |
|---|---|---|
| Git | `git --version` | Always |
| Node.js, LTS version | `node --version` | Web projects |
| Code editor | ask | If they want to see the code |
| Chosen engine | ask | Godot, Unity or Unreal |
| Blender | ask | 3D with custom models |

3. Install only what is missing, from the official site or the system's package manager. Say what it is and ask permission first.
4. If a command isn't found right after installing, close and reopen the terminal.
5. Set up Git with name and email, connect the GitHub or GitLab account through its own login, and never ask for the password in the chat.
6. Prove it works: create the project, open the empty screen and make the first commit and push.

If you can't run commands, give one command at a time, say what should appear and ask them to paste the result.

**Exit:** an empty project opens on their screen and exists in the remote backup.

## When something breaks

Start calmly: "this is normal, and nothing is lost if we have a save point."

1. **Protect.** Check for uncommitted work before anything else, and save it on a separate branch if it matters.
2. **Read the real error.** Look at the terminal and browser console (F12). If you can't see them, ask for the full text or a screenshot.
3. **Reproduce.** Describe the exact steps that cause it.
4. **Find what changed.** Compare with the last version that worked.
5. **One hypothesis, one change, one test.** Don't alter several things at once.
6. **Confirm** by repeating the steps, then commit.
7. If the bug could come back, add a test.

**Two failed attempts: stop.** Don't keep patching. Tell the user what you tried and learned, then choose:
- go back to the last working commit and redo it in a smaller step;
- isolate the problem in a minimal example;
- check the library's official documentation for the installed version.

**Going back safely**
- Undo a commit already pushed: `git revert`, which keeps history.
- See an old version: create a branch from that commit.
- Never use `git reset --hard`, `git clean` or force push without explaining what will be lost and getting a yes.

**No Git and it broke:** copy the whole folder before touching anything, then try to repair, and create the repository as soon as it runs.

## Common symptoms

| Symptom | Look first at |
|---|---|
| Black screen | Console error, camera position, missing light |
| Model missing | File path, scale, orientation, letter case in the name |
| Works on my PC, not online | Paths, letter case, file missing from the commit |
| Gets slower over time | Objects not removed or disposed, repeated listeners |
| Faster on some PCs | Movement tied to frames instead of time |
| No sound | Browsers require a click or key before playing audio |
| AI undoes earlier work | Long conversation: update `_docs/STATE.md` and start a new one |

## Teach a better request

When the user says only "it doesn't work", ask for three things: what they did, what they expected, what happened. Show them that format once; it will help in every future session.
