import copy

from chuyen_re_nhat import cheapest, merge_sort_by

TRIPS = [("05:30", 250, "FT101"), ("06:30", 290, "FT108"), ("07:00", 310, "FT102"),
         ("09:15", 250, "FT103"), ("10:00", 275, "FT110"), ("13:00", 290, "FT105")]


def test_kich_ban_de():
    assert cheapest(TRIPS, 3) == ["FT101", "FT103", "FT110"]
    assert cheapest(TRIPS, 2) == ["FT101", "FT103"]
    assert len(cheapest(TRIPS, 10)) == 6


def test_k_khong_duong_tra_rong():
    assert cheapest(TRIPS, 0) == [] and cheapest(TRIPS, -1) == [] and cheapest(TRIPS, -100) == []


def test_rong_va_k_lon():
    assert cheapest([], 3) == []
    assert cheapest(TRIPS, 6) == cheapest(TRIPS, 100) == ["FT101", "FT103", "FT110", "FT108", "FT105", "FT102"]


def test_cung_gia_giu_thu_tu_gio():
    same = [("05:00", 100, "A"), ("06:00", 100, "B"), ("07:00", 100, "C")]
    assert cheapest(same, 3) == ["A", "B", "C"]
    assert cheapest(same, 2) == ["A", "B"]


def test_khong_sua_trips_va_on_dinh_ngau_nhien():
    import random
    random.seed(7)
    for _ in range(200):
        n = random.randint(0, 40)
        trips = [(f"{i:02d}:00", random.randint(1, 5), f"T{i}") for i in range(n)]
        before = copy.deepcopy(trips)
        ranked = merge_sort_by(trips, lambda t: t[1])
        assert trips == before
        assert ranked == sorted(trips, key=lambda t: t[1])     # sorted() ổn định, chỉ dùng trong test để đối chiếu
