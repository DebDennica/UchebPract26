from django.db import models
from datetime import date, timedelta

class Category(models.Model):
    category = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'category'

    def __str__(self):
        return self.category

class DopMaterial(models.Model):
    dopmaterial = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dop_material'

    def __str__(self):
        return self.dopmaterial


class Factory(models.Model):
    factory = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'factory'

    def __str__(self):
        return self.factory


class MainMaterial(models.Model):
    main_material = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'main_material'

    def __str__(self):
        return self.main_material


class Material(models.Model):
    main_material = models.ForeignKey(MainMaterial, models.DO_NOTHING, blank=True, null=True)
    dop_material = models.ForeignKey(DopMaterial, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'material'

    def __str__(self):
        main = self.main_material.main_material if self.main_material else ""
        dop = self.dop_material.dopmaterial if self.dop_material else ""
        if main and dop:
            return f"{main}, {dop}"
        elif main:
            return main

class OrderProduct(models.Model):
    order = models.ForeignKey('Orders', models.DO_NOTHING, blank=True, null=True, verbose_name="Заказ")
    product = models.ForeignKey('Product', models.DO_NOTHING, blank=True, null=True, verbose_name="Товар")
    variant = models.ForeignKey('Variant', models.DO_NOTHING, blank=True, null=True, verbose_name="Тип товара")
    quantity = models.IntegerField(blank=True, null=True, verbose_name="Кол-во" )
    price_per_unit = models.IntegerField(blank=True, null=True, verbose_name="Цена за единицу")

    class Meta:
        managed = False
        db_table = 'order_product'
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказа"

    def __str__(self):
        return f"{self.product} - {self.price_per_unit} руб."

class Orders(models.Model):
    order_date = models.DateField(blank=True, null=True, verbose_name="Дата заказа")
    user = models.ForeignKey('User', models.DO_NOTHING, blank=True, null=True, verbose_name="Пользователь")

    class Meta:
        managed = False
        db_table = 'orders'
        verbose_name="Заказ"
        verbose_name_plural="Заказы"

    @property
    def total_sum(self):
        total = 0
        for oi in self.orderproduct_set.all():
            qty = oi.quantity or 0
            price = oi.price_per_unit or 0
            total += qty * price
        return total

class Product(models.Model):
    article = models.TextField(blank=True, null=True)
    category = models.ForeignKey(Category, models.DO_NOTHING, blank=True, null=True)
    subcategory = models.ForeignKey('Subcategory', models.DO_NOTHING, blank=True, null=True)
    image = models.TextField(blank=True, null=True)
    name = models.TextField(blank=True, null=True)
    factory = models.ForeignKey(Factory, models.DO_NOTHING, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    material = models.ForeignKey(Material, models.DO_NOTHING, blank=True, null=True)
    price = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'product'

    def __str__(self):
        return self.name


    @property
    def count(self):
        count = 0
        for si in self.stockitem_set.all():
            count += si.quantity_for_order
        return count

    @property
    def count_as_word(self):
        if self.count > 5:
            return "Много"
        else:
            return "Мало"

    @property
    def bg_class(self):
        if self.count <= 3:
            return "low-stock"
        return ""

    @property
    def has_prev_month_orders(self):
        prev_month = (date.today().replace(day=1) - timedelta(days=1)).strftime('%Y-%m')
        return OrderProduct.objects.filter(product=self, order__order_date__startswith=prev_month).exists()

    @property
    def discounted_price(self):
        return round(self.price * 0.75)




class Role(models.Model):
    role = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'role'

    def __str__(self):
        return self.role

class StockItem(models.Model):
    product = models.ForeignKey(Product, models.DO_NOTHING, blank=True, null=True)
    variant = models.ForeignKey('Variant', models.DO_NOTHING, blank=True, null=True)
    quantity_for_order = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'stock_item'

    def __str__(self):
        return f"{self.quantity_for_order} шт."


class Subcategory(models.Model):
    subcategory = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'subcategory'

    def __str__(self):
        return self.subcategory


class User(models.Model):
    second_name = models.TextField(blank=True, null=True)
    first_name = models.TextField(blank=True, null=True)
    last_name = models.TextField(blank=True, null=True)
    login = models.TextField(blank=True, null=True)
    role = models.ForeignKey(Role, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user'

    def __str__(self):
        return f"{self.second_name} {self.first_name} {self.last_name}"


class Variant(models.Model):
    variant = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'variant'

    def __str__(self):
        return self.variant