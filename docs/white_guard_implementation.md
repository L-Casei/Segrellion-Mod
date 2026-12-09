# White Guard implementation

Two traits; five offices; death keeps the trait; retirement frees inheritance. Foundation, restoration, candidate selection, invitation, trials, training, summons, succession, commander promotion, retirement, dismissal, child protection, memorials, book and armour decisions. Four stages based on institutional years, active service, recruitment and generations. Yearly flavour and basic AI. Existing graphics reused. No AGOT files replaced.

## Limitations
- Inheritance is blocked; forced grants attempt to return land, falling back to expulsion. The original AGOT grant-title interaction is not overridden because the current upstream file is not present. Native interaction restrictions and hostile scheme blocking still need in-game verification and integration.
- The Book stores institutional counters via global variables and service years on members; not yet a browsable historical ledger. Two artifact types implemented; other designs and portrait clothing pending.
- White Hall already exists at Winded Glade and Beacon has a special slot; no conflicting second special building added. Dedicated court-position category requires AGOT GUI inspection. Fourth's child protection uses temporary skill modifier, not education engine hooks. Some events are flavour rather than real combat/scheme hooks.
- Static syntax checks only; launch CK3/AGOT and inspect error.log, particularly trait inheritance, court callbacks, decision costs, title grant, succession, Black Moon restoration, AI and artifact creation. No canon starting date specified.
