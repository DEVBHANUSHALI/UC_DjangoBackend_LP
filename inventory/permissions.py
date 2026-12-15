from rest_framework.permissions import BasePermission

class ProductPermission(BasePermission):

    def has_permission(self , request , view):

        # Allow everyone to view products
        if view.action in ["list", "retrieve","recently_added","low_stock"]:
            return True

        # Block users who are not logged in
        if not request.user.is_authenticated:
            return False

        # Check permission to create products
        if view.action == "create":
            return request.user.has_perm("inventory.add_product")

        # Check permission to update products
        if view.action in ["update", "partial_update"]:
            return request.user.has_perm("inventory.change_product")

        # Check permission to delete products
        if view.action == "destroy":
            return request.user.has_perm("inventory.delete_product")

        return False # Block any other action