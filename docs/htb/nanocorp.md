# NanoCorp

**Hack The Box · Windows · Hard**

I completed NanoCorp. The achievement link in my original write-up records the machine as **Pwned**. [Official achievement](https://labs.hackthebox.com/achievement/machine/2122177/802)

## Defensive lessons

My lab notes cover Active Directory authentication, Kerberos, NTLM, SMB, and WinRM. Those systems raise two questions for a Windows defender.

- **Where is NTLM still required?** I would audit its use, validate which systems can use Kerberos, and stage any restriction so that legitimate dependencies are visible before enforcement.
- **Who can use remote administration?** I would restrict WinRM to designated identities and management networks. I would correlate successful remote logons with service activity and nearby Kerberos or NTLM events.

[Official machine page](https://app.hackthebox.com/machines/Nanocorp) · [Back to my HTB lab index](../hack-the-box.md)
