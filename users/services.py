USER_FILTERS = {
    "owners-of-favorite-projects": lambda users, me: users.filter(
        owned_projects__interested_users=me
    ),
    "owners-of-participating-projects": lambda users, me: users.filter(
        owned_projects__participants=me
    ).exclude(pk=me.pk),
    "interested-in-my-projects": lambda users, me: users.filter(
        favorites__owner=me
    ),
    "participants-of-my-projects": lambda users, me: users.filter(
        participated_projects__owner=me
    ).exclude(pk=me.pk),
}


def filter_users(users, filter_key, me):
    if filter_key not in USER_FILTERS:
        return users, None
    return USER_FILTERS[filter_key](users, me).distinct(), filter_key
