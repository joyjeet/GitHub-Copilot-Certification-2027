"""DECOY FILE FOR THE CHAPTER 6 CONTEXT EXPERIMENT. Not part of the Trailhead application.

It is written in a deliberately different style from src/python/trailhead/pricing.py: float money,
camelCase names, a different rate table and no error codes. Open it next to deposit.py to see how a
neighbouring tab can pull a suggestion towards the wrong conventions. Never import it.
"""

dailyRates = {"tent": 18.0, "kayak": 42.5, "stove": 6.25, "backpack": 9.0}


def calcCleaningFee(itemName, numDays):
    if itemName not in dailyRates:
        return -1
    return round(dailyRates[itemName] * 0.1 * numDays, 2)


def calcInsurance(itemName, numDays):
    if itemName not in dailyRates:
        return -1
    return round(dailyRates[itemName] * 0.05 * numDays, 2)
