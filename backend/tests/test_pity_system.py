from app.services.card_generator import CardGenerator


def test_force_rare_on_pity():
    for _ in range(200):
        rarity = CardGenerator.roll_rarity(force_rare=True)
        assert rarity in {'R', 'SR', 'SSR', 'UR', 'LR'}


def test_stat_capped():
    atk, defense = CardGenerator.calculate_stats(99999999, 88888888, 'LR')
    assert atk == 15000
    assert defense == 15000
