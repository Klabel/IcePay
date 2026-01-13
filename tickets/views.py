from django.shortcuts import render, redirect, get_object_or_404
from .models import Session, TicketType, Booking

def session_list(request):
    sessions = Session.objects.filter(available_spots__gt=0).order_by('date', 'time')
    return render(request, 'tickets/session_list.html', {'sessions': sessions})

def ticket_options(request, session_id):
    session = get_object_or_404(Session, id=session_id)
    ticket_types = TicketType.objects.all()
    if request.method == 'POST':
        ticket_type_id = request.POST.get('ticket_type')
        try:
            ticket_type = TicketType.objects.get(id=ticket_type_id)
        except TicketType.DoesNotExist:
            return redirect('ticket_options', session_id=session_id)

        request.session['booking_data'] = {
            'session_id': session_id,
            'ticket_type_id': ticket_type_id,
            'skates_rental': request.POST.get('skates_rental') == 'on',
            'helper_rental': request.POST.get('helper_rental') == 'on',
        }
        
        if ticket_type.name == 'group':
             return redirect('group_details')
        return redirect('payment')
        
    return render(request, 'tickets/ticket_options.html', {'session': session, 'ticket_types': ticket_types})

def group_details(request):
    if request.method == 'POST':
        booking_data = request.session.get('booking_data', {})
        booking_data['child_count'] = int(request.POST.get('child_count', 0))
        booking_data['adult_count'] = int(request.POST.get('adult_count', 0))
        request.session['booking_data'] = booking_data
        return redirect('payment')
    return render(request, 'tickets/group_details.html')

def payment(request):
    booking_data = request.session.get('booking_data')
    if not booking_data:
        return redirect('session_list')
        
    session = get_object_or_404(Session, id=booking_data['session_id'])
    ticket_type = get_object_or_404(TicketType, id=booking_data['ticket_type_id'])
    
    # Calculate price logic
    price = session.base_price + ticket_type.price_modifier
    
    if booking_data.get('skates_rental'):
        price += 300 
    if booking_data.get('helper_rental'):
        price += 300 
        
    total_price = price 

    if request.method == 'POST':
        # Create booking
        booking = Booking.objects.create(
            session=session,
            ticket_type=ticket_type,
            skates_rental=booking_data['skates_rental'],
            helper_rental=booking_data['helper_rental'],
            child_count=booking_data.get('child_count', 0),
            adult_count=booking_data.get('adult_count', 0),
            total_price=total_price,
            is_paid=True
        )
        
        # Update available spots
        spots_taken = 1
        if ticket_type.name == 'group':
             spots_taken = booking.child_count + booking.adult_count
             # Ensure at least 1 spot is taken if counts are 0 (though validation should prevent that)
             if spots_taken == 0: spots_taken = 1
        
        session.available_spots -= spots_taken
        session.save()
        
        return redirect('confirmation', booking_id=booking.id)
        
    return render(request, 'tickets/payment.html', {'total_price': total_price, 'booking_data': booking_data, 'session': session, 'ticket_type': ticket_type})

def confirmation(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, 'tickets/confirmation.html', {'booking': booking})
