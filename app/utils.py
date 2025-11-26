
def calc_percent(real, meta):
    if meta == 0:
        return 0
    try:
        return round((float(real) / float(meta)) * 100, 2)
    except:
        return 0
