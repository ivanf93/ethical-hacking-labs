# Defensive review notes

My official HTB achievements verify completion of the two Windows labs. I use the questions below to turn lab practice into a defensive review. They are review prompts, not claims about the specific configuration of either machine.

| Area | Defensive review |
| --- | --- |
| Service inventory | Identify which services are reachable from each trust zone and confirm that every exposed service is needed. |
| Identity and access | Review account scope, group membership, and service permissions. Verify that privileged rights are limited to accounts that need them. |
| Credential handling | Check that services use appropriate credential storage and that logs and exported artifacts do not contain reusable secrets. |
| Monitoring | Verify that sign-in activity and privilege changes can be correlated with the relevant host, account, and timestamp. |
| Remediation verification | Retest the affected control after a fix and document the expected and observed behavior. |

[Verified NanoCorp achievement](https://labs.hackthebox.com/achievement/machine/2122177/802) · [Verified Overwatch achievement](https://labs.hackthebox.com/achievement/machine/2122177/826)
