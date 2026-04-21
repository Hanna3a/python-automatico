from datetime import datetime

now = datetime.now()
hour = now.hour

if hour < 12 and hour > 3:
    print(f"Bom dia, agora são {hour} horas.")
elif hour >= 12 and hour <= 18:
    print(f"Boa tarde, agora são {hour} horas.")
else:
    print(f"Boa noite, agora são {hour} horas.")