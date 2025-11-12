from rest_framework import permissions

# Map DRF actions to verbs used in role booleans
ACTION_TO_VERB = {
    'list': 'view',
    'retrieve': 'view',
    'create': 'add',
    'update': 'edit',
    'partial_update': 'edit',
    'destroy': 'delete'
}

class RolePermission(permissions.BasePermission):
    """
    Checks that request.user.role has the boolean permission for the view's scope.

    Views should set `permission_scope = 'property'` (singular form matching Role fields).
    Example:
        permission_scope = 'property'
        permission is resolved to can_add_property, can_view_property, etc.
    """

    def has_permission(self, request, view):
        # superuser bypass
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.is_superuser:
            return True

        scope = getattr(view, 'permission_scope', None)
        if not scope:
            # if view doesn't declare scope, allow (or you can default to deny)
            return True

        action = getattr(view, 'action', None)  # for viewsets; else check method mapping
        # For generic views (not viewsets), map method:
        if not action:
            if request.method == 'GET':
                # differentiate retrieve vs list by presence of pk in kwargs
                if getattr(view, 'pk_url_kwarg', None) and view.kwargs.get(view.pk_url_kwarg):
                    action = 'retrieve'
                else:
                    action = 'list'
            elif request.method == 'POST':
                action = 'create'
            elif request.method in ('PUT', 'PATCH'):
                action = 'partial_update' if request.method == 'PATCH' else 'update'
            elif request.method == 'DELETE':
                action = 'destroy'
            else:
                action = None

        verb = ACTION_TO_VERB.get(action, None)
        if not verb:
            # unknown action - deny by default
            return False

        perm_name = f"can_{verb}_{scope}"  # e.g., can_add_property
        role = getattr(user, 'role', None)
        if not role:
            return False
        return bool(getattr(role, perm_name, False))
