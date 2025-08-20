from django.shortcuts import render
from django_user_agents.utils import get_user_agent

def app_info(request):
    user_agent = get_user_agent(request)

    is_mobile = user_agent.is_mobile
    is_tablet = user_agent.is_tablet
    is_pc = user_agent.is_pc

    return render(request, 'app_info.html', {
        'is_mobile': is_mobile,
        'is_tablet': is_tablet,
        'is_pc': is_pc,
    })


