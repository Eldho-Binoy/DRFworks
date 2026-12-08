from rest_framework import serializers
from expense.models import Expenses

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model:Expense