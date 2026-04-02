# views.py
import logging
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import AboutContent, Skill, Profile, Project, Education, ContactInfo, ContactMessage
from .forms import ContactForm

logger = logging.getLogger(__name__)

def home(request):
    active_profile = Profile.objects.filter(is_active=True).first()

    context = {
        'active_profile': active_profile,
        'about_content': AboutContent.objects.first(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'education_entries': Education.objects.all(),
        'contact_info': ContactInfo.objects.first(),
    }
    return render(request, 'floren_app/Home.html', context)

def submit_contact(request):
    print("\n" + "🔴" * 30)
    print("SUBMIT_CONTACT VIEW IS BEING CALLED!")
    print("🔴" * 30)
    print(f"Method: {request.method}")
    print(f"POST data: {request.POST}")
    
    if request.method == 'POST':
        print("\nPOST Data received:")
        for key, value in request.POST.items():
            print(f"  {key}: {value}")
        
        # Get data from POST
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()
        
        # Validate required fields
        if not name:
            print("\n❌ Missing name!")
            messages.error(request, 'Please enter your name.')
            return redirect('home')
            
        if not email:
            print("\n❌ Missing email!")
            messages.error(request, 'Please enter your email.')
            return redirect('home')
            
        if not message_text:
            print("\n❌ Missing message!")
            messages.error(request, 'Please enter your message.')
            return redirect('home')
        
        # Set default subject if empty
        if not subject:
            subject = 'No Subject'
        
        print(f"\nProcessed data:")
        print(f"   Name: {name}")
        print(f"   Email: {email}")
        print(f"   Subject: {subject}")
        print(f"   Message: {message_text[:50]}...")
        
        try:
            # Create the contact message
            message = ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message_text,
            )
            
            print(f"\n✅ SUCCESS: Message saved with ID: {message.id}")
            print(f"   Name: {message.name}")
            print(f"   Email: {message.email}")
            print(f"   Subject: {message.subject}")
            print(f"   Sent at: {message.sent_at}")
            print(f"   Status: {message.status}")
            
            messages.success(request, 'Your message has been sent successfully! We will get back to you soon.')
            return redirect('home')
            
        except Exception as e:
            print(f"\n❌ ERROR: Failed to save message: {e}")
            import traceback
            traceback.print_exc()
            messages.error(request, 'Sorry, there was an error sending your message. Please try again.')
            return redirect('home')
    
    # If not POST, redirect to home
    print("\nNot a POST request, redirecting to home")
    return redirect('home')

@csrf_exempt  # Temporary for testing
def test_submit(request):
    if request.method == 'POST':
        print("TEST VIEW CALLED!")
        print("POST data:", request.POST)
        
        try:
            message = ContactMessage.objects.create(
                name=request.POST.get('name', 'Test'),
                email=request.POST.get('email', 'test@test.com'),
                subject=request.POST.get('subject', 'Test'),
                message=request.POST.get('message', 'Test message'),
            )
            return HttpResponse(f"Success! Message saved with ID: {message.id}")
        except Exception as e:
            return HttpResponse(f"Error: {e}")
    
    return HttpResponse("Send a POST request to this URL")