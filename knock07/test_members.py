from knock07.members import find_member, get_contact, group_names_by_plan
from knock07.models import Member

MEMBERS = [
    Member(1, "sato", "free", "sato@example.com"),
    Member(2, "suzuki", "paid"),
]

MEMBERS_1 = [
    Member(1, "sato", "free", "sato@example.com"),
    Member(2, "suzuki", "paid"),
    Member(3, "aiba", "free", "aiba@example.com"),
]


def test_find_member_1():
    assert find_member(MEMBERS, 1) == MEMBERS[0]


def test_find_member_2():
    assert find_member(MEMBERS, 3) is None


def test_group_names_by_plan_1():
    assert group_names_by_plan(MEMBERS) == {"free": ["sato"], "paid": ["suzuki"]}


def test_group_names_by_plan_2():
    assert group_names_by_plan([]) == {"free": [], "paid": []}


def test_group_names_by_plan_3():
    assert group_names_by_plan(MEMBERS_1) == {
        "free": ["sato", "aiba"],
        "paid": ["suzuki"],
    }


def test_get_contact_1():
    assert get_contact(MEMBERS, 1) == "sato@example.com"


def test_get_contact_2():
    assert get_contact(MEMBERS, 2) == "未登録"


def test_get_contact_3():
    assert get_contact(MEMBERS, 3) == "会員がいません"
