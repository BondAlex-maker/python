def add_time(start, duration, starting_day_of_week=''):
    days_of_week_list = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
    if starting_day_of_week:
        starting_day_of_week_lc = starting_day_of_week.lower()
        index_day_of_week = days_of_week_list.index(starting_day_of_week_lc)
    current_daytime_sign = start.split()[1]
    current_daytime = start.split()[0]
    current_hours = int(current_daytime.split(':')[0])
    current_minutes = int(current_daytime.split(':')[1])

    duration_hours = int(duration.split(':')[0])
    duration_minutes = int(duration.split(':')[1])
    time_h = 0
    if duration_minutes > 60:
        return "Error, duration minutes cannot be more than 60 minutes"
    if current_minutes > 60:
        return "Error, start minutes cannot be more than 60"
    if current_daytime_sign == 'PM':
        time_h = 12 + current_hours + duration_hours
    else:
        time_h = current_hours + duration_hours
    if duration_minutes + current_minutes > 60:
        time_h += 1

    # find in how many days and hours and minutes our new date is
    days = time_h // 24
    hours_left = time_h % 24
    time_minutes = duration_minutes + current_minutes % 60

    # find day of week
    new_day_of_week = '';
    if starting_day_of_week and starting_day_of_week_lc:
        new_day_of_week = days_of_week_list[(index_day_of_week + days) % 7]

    # find is it PM or AM
    if hours_left >= 12:
        new_sign = 'PM'
    else:
        new_sign = 'AM'

    # find if it's tomorrow or which weekday
    new_day = ''
    if days == 1 and starting_day_of_week:
        new_day = (',' if new_day_of_week else '') + ' ' + new_day_of_week.capitalize() + (
            ' ' if new_day_of_week else '') + '(next day)'
    elif days == 1:
        new_day = ' (next day)'
    elif days > 1:
        new_day = (',' if new_day_of_week else '') + ' ' + new_day_of_week.capitalize() + (' ' if new_day_of_week else '')  + '('+str(days)+' days later)'
    elif days == 0 and starting_day_of_week:
        new_day = (',' if new_day_of_week else '') + ' ' + new_day_of_week.capitalize()

    return ('12' if str(hours_left % 12) == '0' else str(hours_left % 12)) + ':' + ('0'+ str(time_minutes % 60) if len(str(time_minutes % 60)) == 1 else str(time_minutes % 60)) + ' ' + new_sign + new_day


print(add_time('2:59 AM', '24:00', 'saturDay'))