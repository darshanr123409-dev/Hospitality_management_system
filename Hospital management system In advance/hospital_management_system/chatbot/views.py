import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .services import get_chatbot_response
from .models import ChatMessage

def index(request):
    return render(request, 'chatbot/chat.html', {'active': 'chatbot'})

@csrf_exempt
def chat_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            message = data.get('message', '').strip()
        except Exception:
            message = request.POST.get('message', '').strip()

        if not message:
            return JsonResponse({'error': 'Message cannot be empty'}, status=400)

        response_text = get_chatbot_response(message)
        
        # Save chat message to DB
        user = request.user if request.user.is_authenticated else None
        ChatMessage.objects.create(
            user=user,
            user_query=message,
            bot_response=response_text
        )

        return JsonResponse({
            'status': 'success',
            'query': message,
            'response': response_text
        })
    return JsonResponse({'error': 'Only POST method allowed'}, status=405)
