# Overwatch

**Hack The Box · Windows · Medium**

I completed Overwatch. The achievement link in my original write-up records the machine as **Pwned**. [Official achievement](https://labs.hackthebox.com/achievement/machine/2122177/826)

## Defensive lessons

My lab notes cover SQL Server in a Windows domain, service identities, DNS, SMB, and remote administration. I took away two checks for environments with this mix of services.

- **Review what database service identities can reach.** I would inventory the identities running SQL Server, confirm their permissions are limited to the required systems, and correlate SQL authentication activity with Windows logons.
- **Check supporting infrastructure before assuming the database is the only boundary.** I would restrict who can update DNS records, verify SMB signing against policy, and limit WinRM access to approved administrative identities and networks.

[Official machine page](https://app.hackthebox.com/machines/Overwatch) · [Back to my HTB lab index](../hack-the-box.md)
