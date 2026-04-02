from pydantic import BaseModel


class RewardAdRequest(BaseModel):
    ad_type: str = 'reward'
    reward_type: str
    reward_amount: int = 1


class RewardAdResponse(BaseModel):
    granted: bool
    message: str
