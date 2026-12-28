Information Security questions usually describe something going wrong and ask for the control that addresses the **cause**. Several options will sound safe. The best answer is the one that removes the weakness; the others hide it or solve a different problem.

## Start with the goal under threat

| Goal | Broken when | Typical controls |
|---|---|---|
| Confidentiality | Someone reads what they should not | Encryption, access control |
| Integrity | Data is changed without permission | Hashes, signatures, constraints |
| Availability | Users cannot reach the service | Redundancy, backups, rate limits |

A defaced website is an integrity problem. A flooded one is an availability problem. Naming the goal first removes at least one option in many questions.

## Which key does what

| Purpose | Key used to create | Key used to open or check |
|---|---|---|
| Send a secret message | Receiver's public key | Receiver's private key |
| Sign a document | Sender's private key | Sender's public key |

**Memory aid:** a private key is used only by its owner. If a step must be possible for the public, it uses a public key. Anyone may write to you or verify you; only you may read or sign.

In real systems the two kinds of cryptography work together. Asymmetric methods are slow, so they are used to agree on a short symmetric key, and a cipher such as AES then protects the data itself. That is how HTTPS works in outline.

## Hashing is not encryption

Encryption can be reversed with a key. A cryptographic hash is designed not to be reversed. Passwords should be stored with a **slow, salted** algorithm such as Argon2 or bcrypt.

- The **salt** is a random value stored with each hash. It makes two users with the same password have different hashes, and defeats precomputed tables.
- The **slowness** makes each guess expensive for an attacker who has stolen the table.

If you are shown a table in which two users have identical password hashes, the missing element is the salt.

## Injection and scripts

SQL injection happens when input is joined into a query as text:

```python
q = "SELECT * FROM users WHERE name = '" + name + "'"      # unsafe
cur.execute("SELECT * FROM users WHERE name = ?", (name,))  # safe
```

The second form sends the value separately, so it can never become part of the command. Hiding error messages or checking input only in the browser leaves the hole open.

Cross-site scripting is similar, but the victim is another user's browser. The main defence is to encode output for the place where it appears, supported by a content security policy.

## Authentication is not authorisation

A student opens `/invoice?id=1042`, changes the number to 1043 and sees a classmate's invoice. The student is logged in, so authentication worked. What failed is authorisation: the server did not check that this invoice belongs to this user. Making the ID harder to guess is not a fix. The server must check ownership on every request.

## Least privilege

A reporting tool that only reads data should connect with an account that can only read. If the tool is compromised, the attacker cannot delete tables. The same reasoning applies to staff accounts, API tokens and file permissions.

## Putting a number on risk

`Annual loss expectancy = loss per incident × incidents per year`

**Worked example.** An outage costs Rs 200,000 and happens about once every two years. The expected annual loss is 200,000 × 0.5 = Rs 100,000. A control costing Rs 150,000 a year is hard to justify on money alone, although safety or legal duties may still require it. After that you can **reduce**, **transfer** (insurance), **avoid** or **accept** the risk.

## Firewalls, IDS and backups

A firewall enforces rules about which traffic may pass. An intrusion detection system looks for suspicious patterns and raises an alert; an intrusion *prevention* system can also block. Neither helps much once ransomware has encrypted your files. For that you need backups that are kept offline or otherwise unchangeable, and that have been **restored in a test**. A backup that is permanently connected can be encrypted along with everything else.

## Mistakes that cost marks

- Saying HTTPS prevents SQL injection. It protects data in transit and does nothing about how the server builds a query.
- Counting two passwords as two factors. Factors must be of different kinds.
- Encrypting stored passwords. A stolen key then reveals all of them.
- Relying on secrecy of the design in place of a proper control.

## How to revise it

For one familiar system, such as your university portal, list three assets, one threat to each, and one control. Then ask what still fails if that control is bypassed. This short exercise covers risk, defence in depth and the design principles in the outline. In Pakistan, also read a summary of the Prevention of Electronic Crimes Act 2016, since the course outline includes cybercrime law and ethics.
