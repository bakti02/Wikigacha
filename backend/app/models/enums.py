from enum import Enum


class Rarity(str, Enum):
    C = 'C'
    U = 'U'
    R = 'R'
    SR = 'SR'
    SSR = 'SSR'
    UR = 'UR'
    LR = 'LR'


class BattleType(str, Enum):
    single = 'single'
    team = 'team'
    raid = 'raid'
    random = 'random'
