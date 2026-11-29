import requests
import datetime as dt

def fetch_weather(hours):
    start_hour = dt.datetime.now()
    end_hour = start_hour + dt.timedelta(hours = hours - 1)
    start_hour = start_hour.strftime('%Y-%m-%dT%H:00')
    end_hour = end_hour.strftime('%Y-%m-%dT%H:00')

    response = requests.get('https://api.open-meteo.com/v1/forecast', 
                        params={
                            'latitude': 51.5072,
                            'longitude': -0.1276,
                            'hourly': 'temperature_2m,precipitation_probability',
                            'timezone': 'Europe/London',
                            'start_hour': start_hour,
                            'end_hour': end_hour,                 
                        },
                        timeout = 10)
    response.raise_for_status()
    return response.json()


def get_advice(temperatures, precipitation_probs):
    t_min = min(temperatures)
    p_max = max(precipitation_probs)

    if t_min < 5:
        p1 = '气温低于5°C，记得穿厚衣服'
    else:
        p1 = '不太冷，薄外套就够了'
    
    if p_max > 50:
        p2 = '可能要下雨，记得带伞'
    else:
        p2 = '不用带伞'
    
    return p1, p2

def main():
    try:
        weather = fetch_weather(hours = 12)
        #print(weather)
    except requests.exceptions.RequestException as e:
        print('获取天气失败', e)
        return

    times = weather['hourly']['time']
    temperatures = weather['hourly']['temperature_2m']
    precipitation_probs = weather['hourly']['precipitation_probability']

    for time, temperature, precipitation_prob in zip(times, temperatures, precipitation_probs):
        time = time[11:]
        temperature = str(temperature) + '°C'
        precipitation_prob = str(precipitation_prob) + '%'
        print(time, temperature, precipitation_prob)
        
    p1, p2 = get_advice(temperatures, precipitation_probs)
    print(p1)
    print(p2)

if __name__ == '__main__':
    main()