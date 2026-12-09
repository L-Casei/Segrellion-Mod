# White Guard: initial implementation

- One sworn trait and one dishonour trait. Commander is a court office, not a trait.
- Five globally tracked seats; death frees the seat without removing the deceased's trait.
- Native inheritance blocker; explicit landed candidates excluded. Forced title transfers attempt to return the title to its previous living holder; if no legal return target exists the member is expelled. Full grant UI prevention still requires inspection of the current AGOT grant-title interaction.
- Original White Hall building chain in Winded Glade is untouched; Beacon already has a special building chain. A new garrison building slot, armours, book, evolution rewards, detailed trials, assassination integration, candidate selection and custom court UI category are pending.
- Existing DDS references are temporary. No new graphics are required for this initial patch.
- Manual testing in CK3/AGOT required: found, fill, death, succession, promotion, retirement, forced grants, restoration, AI and error.log. No historical founding date assumed.
