import os
import sys
import django

# Set up Django environment
sys.path.append(r'c:/Users/Habeeba Mol M A/Desktop/nutritionpro/nutritionpro/nutritionpro')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nutritionpro.settings')
django.setup()

from nutrition.models import DietPlan, DietPlanMeal, CustomerDietPlan

print('Looking for plan with ID 5...')

try:
    plan = DietPlan.objects.get(id=5)
    print(f'Found plan: {plan.title}')
    
    # Check if plan is assigned to any clients
    assignments = CustomerDietPlan.objects.filter(diet_plan=plan)
    if assignments.exists():
        print(f'Plan has {assignments.count()} assignments - removing them first')
        assignments.delete()
    
    # Delete all meals associated with this plan
    meals = DietPlanMeal.objects.filter(diet_plan=plan)
    meals_count = meals.count()
    meals.delete()
    print(f'Deleted {meals_count} meals')
    
    # Delete the plan
    plan_title = plan.title
    plan.delete()
    print(f'Successfully deleted plan: {plan_title}')
    
except DietPlan.DoesNotExist:
    print('No plan found with ID 5')
except Exception as e:
    print(f'Error deleting plan: {e}')
    import traceback
    traceback.print_exc()
