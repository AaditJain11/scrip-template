# Using Scrip on Another Device

Your GitHub access key stays only in the browser where you entered it, and GitHub shows a new token only once. To sign in on a phone or second laptop without creating a new token, use Scrip Web's encrypted hand-off.

## Step-by-Step Hand-Off
1. **On your signed-in device:** Open **Setup** in Scrip Web and scroll to **Use Scrip on another device**.
2. Click **Create link**. Scrip encrypts your key in your browser using a fresh 10-character code (`XXXXX-XXXXX`). The link expires after **30 minutes**.
3. Click **Copy link** and send the link to your second device (for example in a private message to yourself).
4. **Send the code separately** (read it aloud or send it on a different channel — there is intentionally no Copy button for the code).
5. **On your second device:** Open the link (or paste it into **Have a link from another device?** on the Setup screen). Scrip removes the encrypted fragment from the address bar immediately.
6. Type the 10-character code (lowercase, spaces, and hyphens all work), choose whether to **Remember on this device**, and click **Connect**.
7. Back on your first device, click **Done** to clear the link and code from memory, and delete the message containing the link.

## Security Warning
> Send the link and the code in different ways, for example the link in a message and the code read aloud. Anyone with both can use your key. Delete the message afterwards.

## Honest Scope & Revoking Access
- **All devices share one key.** Clicking **Sign out** removes the key from that browser only; your other devices stay signed in.
- To cut off **every** device at once, delete the token on GitHub at [Personal access tokens](https://github.com/settings/personal-access-tokens).
- You can also save your GitHub access key in a **password manager** when you first create it.
