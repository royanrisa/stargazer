# === Stage 23: HTML-отчёт ===
# Project: StarGazer
def escape(value):
    if value is None:
        return ''
    text = str(value)
    text = text.replace('&', '&amp;')
    text = text.replace('<', '&lt;')
    text = text.replace('>', '&gt;')
    text = text.replace('"', '&quot;')
    return text


def format_object(obj):
    parts = []
    parts.append('<tr>')
    parts.append('<td>%s</td>' % escape(obj.get('name')))
    parts.append('<td>%s</td>' % escape(obj.get('type')))
    parts.append('<td>%s</td>' % escape(obj.get('magnitude')))
    parts.append('<td>%s</td>' % escape(obj.get('constellation')))
    parts.append('</tr>')
    return '\n'.join(parts)


def format_observation(obs):
    parts = []
    parts.append('<tr>')
    parts.append('<td>%s</td>' % escape(obs.get('date')))
    parts.append('<td>%s</td>' % escape(obs.get('observer')))
    parts.append('<td>%s</td>' % escape(obs.get('conditions')))
    parts.append('<td>%s</td>' % escape(obs.get('equipment')))
    parts.append('</tr>')
    return '\n'.join(parts)


def generate_report(observations, objects):
    object_map = {o['name']: o for o in objects}
    lines = []
    lines.append('<!DOCTYPE html>')
    lines.append('<html>')
    lines.append('<head>')
    lines.append('<meta charset="utf-8">')
    lines.append('<title>StarGazer Journal</title>')
    lines.append('</head>')
    lines.append('<body>')
    lines.append('<h1>StarGazer Journal</h1>')
    lines.append('<h2>Observations</h2>')
    lines.append('<table border="1">')
    lines.append('<tr>')
    lines.append('<th>Date</th>')
    lines.append('<th>Observer</th>')
    lines.append('<th>Conditions</th>')
    lines.append('<th>Equipment</th>')
    lines.append('</tr>')
    for obs in observations:
        obj = object_map.get(obs.get('object'))
        target = escape(obj['name'] if obj else obs.get('object'))
        lines.append(format_observation(obs))
    lines.append('</table>')
    lines.append('<h2>Objects</h2>')
    lines.append('<table border="1">')
    lines.append('<tr>')
    lines.append('<th>Name</th>')
    lines.append('<th>Type</th>')
    lines.append('<th>Magnitude</th>')
    lines.append('<th>Constellation</th>')
    lines.append('</tr>')
    for obj in objects:
        lines.append(format_object(obj))
    lines.append('</table>')
    lines.append('</body>')
    lines.append('</html>')
    return '\n'.join(lines)
