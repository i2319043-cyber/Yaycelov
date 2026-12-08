# -*- coding: utf-8 -*-
"""Сборка PDF «ОКО ДРЕВА» (A4): обложка, схема, разбор, протокол, источники.
Запуск: python3 gen_pdf.py   (нужен reportlab)
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Image, Table, TableStyle, PageBreak, KeepTogether)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)

pdfmetrics.registerFont(TTFont('DV', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('RUN', os.path.join(HERE, 'NotoSansRunic.ttf')))

INK = colors.HexColor('#1a1714')
SOFT = colors.HexColor('#4a4237')
OCHRE = colors.HexColor('#92743a')
RED = colors.HexColor('#7c2b1b')
BG = colors.HexColor('#f3ede0')
BG2 = colors.HexColor('#e9e0cc')

st_title = ParagraphStyle('t', fontName='DVB', fontSize=25, leading=29, fillColor=INK,
                          alignment=TA_CENTER, spaceAfter=6)
st_sub = ParagraphStyle('s', fontName='DV', fontSize=11.5, leading=16, fillColor=OCHRE,
                        alignment=TA_CENTER, spaceAfter=14)
st_h = ParagraphStyle('h', fontName='DVB', fontSize=15, leading=19, fillColor=INK,
                      spaceBefore=10, spaceAfter=6)
st_h2 = ParagraphStyle('h2', fontName='DVB', fontSize=11.5, leading=15, fillColor=RED,
                       spaceBefore=8, spaceAfter=3)
st_p = ParagraphStyle('p', fontName='DV', fontSize=9.6, leading=14.6, fillColor=INK,
                      alignment=TA_JUSTIFY, spaceAfter=5)
st_li = ParagraphStyle('li', parent=st_p, leftIndent=12, bulletIndent=2, spaceAfter=3)
st_small = ParagraphStyle('sm', fontName='DV', fontSize=8.2, leading=11.6, fillColor=SOFT,
                          alignment=TA_JUSTIFY)

def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))

RUNIC = set('ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ')
def rn(t):
    """Экранирует текст и оборачивает рунические знаки в шрифт Noto Sans Runic."""
    out, buf, run = [], '', []
    for ch in t:
        if ch in RUNIC:
            if buf: out.append(esc(buf)); buf = ''
            run.append(ch)
        else:
            if run: out.append('<font name="RUN" size="11">%s</font>' % ''.join(run)); run = []
            buf += ch
    if buf: out.append(esc(buf))
    if run: out.append('<font name="RUN" size="11">%s</font>' % ''.join(run))
    return ''.join(out)

def deco(canvas, doc):
    W, H = A4
    canvas.saveState()
    canvas.setFillColor(BG); canvas.rect(0, 0, W, H, stroke=0, fill=1)
    canvas.setStrokeColor(SOFT); canvas.setLineWidth(0.8)
    canvas.rect(14*mm, 14*mm, W - 28*mm, H - 28*mm)
    canvas.setStrokeColor(OCHRE); canvas.setLineWidth(0.4)
    canvas.rect(17*mm, 17*mm, W - 34*mm, H - 34*mm)
    canvas.setFillColor(SOFT); canvas.setFont('DV', 7.4)
    canvas.drawCentredString(W/2, 10.5*mm, '«ОКО ДРЕВА» · рунический скрипт на руку · стр. %d' % doc.page)
    canvas.restoreState()

doc = BaseDocTemplate(os.path.join(OUT, 'СКРИПТ_на_руку.pdf'), pagesize=A4,
                      leftMargin=22*mm, rightMargin=22*mm,
                      topMargin=20*mm, bottomMargin=20*mm,
                      title='Око Древа — рунический скрипт на руку',
                      author='Собрано по открытым источникам',
                      subject='Руны, интуиция, практика')
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='f')
doc.addPageTemplates([PageTemplate(id='main', frames=[frame], onPage=deco)])

F = []

# ---------------------------------------------------------------- обложка
F.append(Spacer(1, 4*mm))
F.append(Paragraph('ОКО ДРЕВА', st_title))
F.append(Paragraph('рунический скрипт на руку<br/>для развития интуиции, ясности и предвидения', st_sub))

img = Image(os.path.join(OUT, 'hand_left.png'))
scale = min(96*mm / img.imageWidth, 176*mm / img.imageHeight)
img.drawWidth, img.drawHeight = img.imageWidth*scale, img.imageHeight*scale
F.append(img)
F.append(Spacer(1, 5*mm))
F.append(Paragraph(
    'Скрипт собран только из 24 знаков Старшего Футарка — без авторских глифов. '
    'Логика: <b>пальцы</b> принимают, <b>ладонь</b> обрабатывает (око — древо — котелок — врата), '
    '<b>запястье</b> закрепляет палиндромом ' + rn('ᛟᚨᛗᚨᛟ') + '. Подробный разбор, история и источники — '
    'в файле «АНАЛИЗ.md», карманная версия — «РИТУАЛ.md».', st_small))
F.append(PageBreak())

# ---------------------------------------------------------------- схема + разбор
F.append(Paragraph('Схема и порунный разбор', st_h))
im2 = Image(os.path.join(OUT, 'hand_scheme.png'))
s2 = min(92*mm / im2.imageWidth, 150*mm / im2.imageHeight)
im2.drawWidth, im2.drawHeight = im2.imageWidth*s2, im2.imageHeight*s2

rows = [
    ['№', 'Знак', 'Роль в скрипте', 'Место'],
    ['1', 'Соулу ᛊ', '«око»: свет видения, ясность', 'центр ладони, верх'],
    ['2', 'Эйваз ᛇ', 'ствол Древа: связь «низ–верх»', 'центр ладони'],
    ['3', 'Кеназ ᚲ ×2', 'два огня: освещают скрытое', 'по бокам от ствола'],
    ['4', 'Перт ᛈ', 'котелок: вскрытие тайного', 'центр ладони, низ'],
    ['5', 'Дагаз ᛞ ×2', 'врата дня: проявление', 'по сторонам'],
    ['6', 'Лагуз ᛚ ×5', 'потоки интуиции и русло', 'над запястьем'],
    ['7', 'Наутиз ᚾ ×3', 'мера и срок (по «Речам Сигрдривы»)', 'на ногтях'],
    ['8', 'Альгиз ᛉ', 'щит: канал открыт, но ограждён', 'большой палец'],
    ['9', 'Отала ᛟ ×2', 'опора рода, устойчивость', 'запястье, края'],
    ['10', 'Ансуз ᚨ ×2', 'приём и оформление в слово', 'запястье'],
    ['11', 'Манназ ᛗ', 'оператор: «я»', 'запястье, центр'],
    ['12', 'рамки', 'границы манжеты, «замок»', 'запястье'],
]
CS = ParagraphStyle('c', fontName='DV', fontSize=8.3, leading=10.6, fillColor=INK)
data = [[Paragraph(('<b>%s</b>' % rn(c)) if j in (0, 1) else esc(c), CS)
         for j, c in enumerate(r)] for r in rows]
tbl = Table(data, colWidths=[6*mm, 17*mm, 27*mm, 20*mm], repeatRows=1)
tbl.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), BG2),
    ('GRID', (0, 0), (-1, -1), 0.35, colors.HexColor('#9b8f79')),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('LEFTPADDING', (0, 0), (-1, -1), 2.6), ('RIGHTPADDING', (0, 0), (-1, -1), 2.6),
    ('TOPPADDING', (0, 0), (-1, -1), 2.2), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
]))

side = Table([[im2, tbl]], colWidths=[94*mm, 72*mm])
side.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'),
                          ('LEFTPADDING', (0, 0), (-1, -1), 0),
                          ('RIGHTPADDING', (0, 0), (-1, -1), 0)]))
F.append(side)
F.append(Spacer(1, 4*mm))
F.append(Paragraph('Три уровня скрипта', st_h2))
F.append(Paragraph(
    '<b>Пальцы — приём.</b> Наутиз на трёх ногтях: «мера и срок» (единственная руна, для которой '
    'первоисточник прямо называет место на руке — «Речи Сигрдривы», 7: «на ногте пометь Наудит»). '
    'Альгиз на большом пальце — щит: канал открыт, но ограждён.', st_p))
F.append(Paragraph(
    '<b>Ладонь — обработка.</b> По центральной оси: Соулу («око») → Эйваз («древо») → Перт («котелок»). '
    'По сторонам: два Кеназ («огни») и два Дагаз («врата дня»), ниже — Лагуз («потоки»). '
    'Это композиция, а не случайный набор: свет сверху, корни снизу, огни по бокам.', st_p))
F.append(Paragraph(
    '<b>Запястье — закрепление.</b> Палиндром ' + rn('ᛟᚨᛗᚨᛟ') + ' (Отала · Ансуз · Манназ · Ансуз · Отала) '
    'читается одинаково в обе стороны — «замок» в традиции вязи. Манназ в центре = оператор, «я».', st_p))
F.append(Spacer(1, 2*mm))
F.append(Paragraph(
    'Правило первоисточника: <b>резать → разгадывать → окрашивать</b> («Речи Высокого», 144). '
    'Каждый знак наносится отдельно и проговаривается по имени; оговор — после завершения всего скрипта.',
    st_small))
F.append(PageBreak())

# ---------------------------------------------------------------- правая рука + нанесение
F.append(Paragraph('Обе руки · как наносить', st_h))
im3 = Image(os.path.join(OUT, 'hand_right.png'))
s3 = min(84*mm / im3.imageWidth, 150*mm / im3.imageHeight)
im3.drawWidth, im3.drawHeight = im3.imageWidth*s3, im3.imageHeight*s3
F.append(Paragraph('Правая рука (тыльная сторона)', st_h2))
F.append(im3)
F.append(Paragraph(
    'Скрипт симметричен относительно оси кисти. Большой палец — Альгиз («щит»), ногти — Наутиз '
    '(единственная руна, для которой первоисточник прямо называет место на руке: «на ногте пометь Наудит»). '
    'Для левши удобнее наносить на правую руку — смысл от руки не меняется.', st_p))
F.append(Paragraph('Порядок (10–15 минут)', st_h2))
for i, t in enumerate([
    '<b>Подготовка.</b> Вымойте и высушите руки. Спокойное место, телефон в авиарежим.',
    '<b>Разметка.</b> Тонкая ось от середины запястья к среднему пальцу; две линии рамок манжеты.',
    '<b>Резание.</b> По одной руне, проговаривая имя: манжета → русло → котелок → врата → древо → око → огни → потоки → щит → ногти.',
    '<b>Окрашивание.</b> Обведите линии вторым слоем — «закрепите».',
    '<b>Оговор.</b> Три раза, спокойно, глядя на руку (текст на след. странице).',
    '<b>Закрытие.</b> «Скрипт закрыт. Работает до смывания». Поблагодарите.',
], 1):
    F.append(Paragraph('%d. %s' % (i, t), st_li))
F.append(Spacer(1, 2*mm))
F.append(Paragraph(
    'Материалы: гелиевая ручка (1–2 дня), медицинский маркер (3–7 дней), хна без ППД (1–2 недели). '
    'Тест на аллергию — обязательно, 24 ч. Не наносить на повреждённую кожу, родинки, шрамы. '
    '«Активация кровью» из форумов — не рекомендуется: риск инфекции.', st_small))
F.append(PageBreak())

# ---------------------------------------------------------------- оговор и протокол
F.append(Paragraph('Оговор и протокол на 30 дней', st_h))
F.append(Paragraph('Полный оговор (при нанесении)', st_h2))
F.append(Paragraph(
    '«Именем своего пути и своей волей. <b>Соулу</b> — око, дай мне видеть ясно. '
    '<b>Эйваз</b> — древо, дай опору. <b>Кеназ</b> — огонь, освети скрытое. '
    '<b>Перт</b> — тайна, открой закрытое. <b>Дагаз</b> — день, яви то, что придёт. '
    '<b>Лагуз</b> — вода, принеси знание потоком. <b>Ансуз</b> — слово, дай понять и назвать. '
    '<b>Манназ</b> — я здесь и сейчас, собран и спокоен. <b>Отала</b> — род, дай устойчивость. '
    '<b>Альгиз</b> — щит, сохрани меня и близких от вреда душевного и телесного. '
    '<b>Наутиз</b> — нужда, держи меня в сроке и мере. Скрипт мой, работай в мою пользу и во вред никому. '
    'Да будет так».', st_p))
F.append(Paragraph('Краткий (на каждый день)', st_h2))
F.append(Paragraph(
    '«Соулу видит, Эйваз ведёт, Кеназ освещает, Перт открывает, Лагуз приносит, Дагаз проявляет, '
    'Ансуз говорит, Манназ держит, Отала укрепляет, Альгиз хранит, Наутиз ведёт к сроку. Да будет так».', st_p))

F.append(Paragraph('Ежедневный цикл', st_h2))
for t in [
    '<b>Утро (2 мин).</b> Посмотреть на руку, краткий оговор, один вопрос: «что мне важно заметить сегодня?».',
    '<b>Вечер (5 мин).</b> Дневник: три предчувствия на завтра с вероятностью 0–100% + одно наблюдение о теле.',
    '<b>Неделя (10 мин).</b> Посчитать калибровку: доля сбывшихся прогнозов с уверенностью выше 70%.',
    '<b>2 раза в неделю.</b> Интероцепция: посчитать пульс вниманием 25–45 сек без пальцев, сверить с часами.',
    '<b>Раз в неделю.</b> Записать сон сразу при пробуждении (3 строки).',
]:
    F.append(Paragraph(t, st_li))
F.append(Spacer(1, 2*mm))
F.append(Paragraph(
    'Почему это важнее самого рисунка: интуиция надёжна там, где есть регулярная среда и быстрая обратная связь '
    '(Kahneman &amp; Klein, 2009); восприятие тела тренируемо (Sugawara et al., 2020). Без фиксации исходов '
    'растёт не точность, а самоуверенность.', st_small))

F.append(PageBreak())
# ---------------------------------------------------------------- безопасность + источники
F.append(Paragraph('Безопасность, мифы, источники', st_h))
F.append(Paragraph('Стоп-сигналы', st_h2))
F.append(Paragraph(
    'Смыть немедленно и не повторять в этот день: сильная головная боль, тошнота, головокружение, '
    'нарастающая тревога, зуд или покраснение кожи. Головная боль — самый частый побочный эффект по отзывам '
    'практикующих, и она не является «знаком силы». Не начинать при острых психических состояниях, эпилепсии, '
    'беременности — без консультации специалиста. Скрипт не заменяет медицинскую и психологическую помощь.', st_p))
F.append(Paragraph('Деактивация', st_h2))
F.append(Paragraph(
    'Смыть тёплой водой с мылом: «Скрипт, спасибо за работу. Снимаю, благодарю, отпускаю». '
    'Бумажную копию — сжечь над раковиной с теми же словами. Курс: 7 дней носки → смыть → 3 дня паузы.', st_p))
F.append(Paragraph('Мифы', st_h2))
F.append(Paragraph(
    '· «Вегвизир — древний компас викингов» — нет, первая фиксация: рукопись Huld, 1860 г.<br/>'
    '· «Славянские руны — древняя письменность» — «черты и резы» упомянуты в источниках, но как система '
    'не сохранились; популярные наборы — современные реконструкции, «Велесова книга» и «Буквица» — новодел.<br/>'
    '· «25-я руна Одина» — введена Ральфом Блумом в 1982 г., в Футарке 24 знака.<br/>'
    '· «Нужно зеркалить руны для правой руки» — строгого правила нет; в скрипте руны не зеркалятся, '
    'меняется расположение блока.', st_p))

F.append(Paragraph('Источники', st_h2))
src = [
    '«Речи Высокого» (Hávamál), 138–145; «Речи Сигрдривы» (Sigrdrífumál), 5–19 — древнеисландский текст и переводы.',
    'Черноризец Храбр, «О письменах» (о «чертах и резах»); Б. А. Рыбаков о черняховских календарях («Вокруг света»).',
    'Дохристианская письменность у славян — обзор (Википедия); Vegvísir и рукопись Huld (1860) — Wikipedia.',
    'chernayamagiya.com — «Став для открытия ясновидения» (Рейгар, 2014), отзывы 2014–2023.',
    'tonkimir.ru — тест става на 20+ практиках; magizmo.ru (Schtolz); tarotman.ru; elarus.ru (Вяземский).',
    'Kahneman D., Klein G. (2009). Conditions for Intuitive Expertise. American Psychologist, 64(6).',
    'Klein G. (1998). Sources of Power. MIT Press.',
    'Sugawara et al. (2020). Effects of interoceptive training on decision making, anxiety, somatic symptoms. BioPsychoSocial Medicine.',
]
for i, s in enumerate(src, 1):
    F.append(Paragraph('%d. %s' % (i, esc(s)), st_small))
F.append(Spacer(1, 4*mm))
F.append(Paragraph(
    'Комплект: 01_скрипт_левая_рука.png · 02_скрипт_правая_рука.png · 03_разбор_схемы.png · '
    'СКРИПТ_на_руку.pdf · АНАЛИЗ.md · РИТУАЛ.md', st_small))

doc.build(F)
print('PDF готов:', os.path.join(OUT, 'СКРИПТ_на_руку.pdf'))
