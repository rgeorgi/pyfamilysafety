import datetime
from typing import List, Dict

import pydantic
from pydantic import model_validator, field_validator


class AlottedInterval(pydantic.BaseModel):
    begin: datetime.time
    end: datetime.time

    def __repr__(self) -> str:
        return f'{self.begin.strftime("%H:%M")}--{self.end.strftime("%H:%M")}'

class DailyRestriction(pydantic.BaseModel):
    day: str
    allowance: int
    allottedIntervals: List[AlottedInterval]

    @property
    def allowance_minutes(self) -> int:
        return self.allowance // 60

class Schedule(pydantic.BaseModel):
    enabled: bool
    appliesTo: str
    platformName: str
    dailyRestrictions: List[DailyRestriction]
    usage: int
    isLimitSet: bool
    isLimitSetForToday: bool

    def restriction_for_date(self,
                             date: datetime.date = datetime.datetime.now().date()) -> DailyRestriction:
        return [dr for dr in self.dailyRestrictions
                if dr.day == date.strftime("%A").lower()][0]

    @field_validator('dailyRestrictions', mode='before')
    @classmethod
    def validate_daily_restrictions(cls, values: Dict[str, DailyRestriction]):
        restrictions = []
        for day in values:
            restrictions.append(DailyRestriction(day=day, **values[day]))
        return restrictions




