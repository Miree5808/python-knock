from knock07.models import Member, Plan


def find_member(members: list[Member], member_id: int) -> Member | None:
    return next((member for member in members if member.id == member_id), None)


def group_names_by_plan(members: list[Member]) -> dict[Plan, list[str]]:
    results = {}
    plans: list[Plan] = ["free", "paid"]
    for plan in plans:
        matched_members = [member.name for member in members if member.plan == plan]
        results[plan] = matched_members
    return results


def get_contact(members: list[Member], member_id: int) -> str:
    target_member = find_member(members, member_id)
    if target_member is None:
        return "会員がいません"
    if target_member.email is None:
        return "未登録"
    return target_member.email
