from django.contrib import admin
from shop.model import Order, OrderProduct

class OrderProductInLine(admin.TabularInline):
    model  = OrderProduct
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderProductInLine]
    list_display = ["order_date", "user"]
    readonly_fields = ["total_sum_display"]
    fieldsets = (
        ("Основнач информация", {"fields":['order_date', 'user']}),
        ("сумма заказа", {"fields":[total_sum_display]})
    )

    def total_sum_display(self, obj):
        return obj.total_sum
    total_sum_display.short_description = "общая сумма"
