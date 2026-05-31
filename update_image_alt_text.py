from pathlib import Path
import re
root = Path(r'c:\Users\Brigh\Desktop\yoga\yoga')
html_files = list(root.glob('*.html'))
re_img = re.compile(r'<img\s+([^>]*?)>', flags=re.IGNORECASE)
re_alt = re.compile(r'alt\s*=\s*(["\'])(.*?)\1', flags=re.IGNORECASE)
re_src = re.compile(r'src\s*=\s*(["\'])(.*?)\1', flags=re.IGNORECASE)
ignore = ['shape', 'line', 'banner_left', 'banner_right', 'footer_shape', 'aboutus_top_shape', 'aboutus_bottom_shape', 'specialties_left_line', 'specialties_right_line', 'testimonial_left_shape', 'testimonial_right_shape', 'blog_posts_left_shape', 'blog_posts_right_shape', 'services_left_shape', 'our_mission_shape', 'our_vision_shape', 'get_in_touch_shape', 'faq_bar_line', 'icon-folder', 'favicon']
mapping = [
    (['yogastic_logo'], 'Yoga and homeopathy brand logo from India'),
    (['about_page_aboutus_image'], 'Yoga and homeopathy about image'),
    (['mission.jpg'], 'Yoga mission and wellness image'),
    (['vission.jpg'], 'Yoga vision and healing image'),
    (['ser01.jpg','ser02.jpg','ser03.jpg','ser04.jpg','ser05.jpg','ser06.jpg','ser07.jpg','ser08.jpg','ser09.jpg','ser10.jpg','ser1.jpg','ser2.jpg','ser3.jpg','ser4.jpg','ser5.jpg','ser6.jpg','ser7.jpg'], 'Yoga and homeopathy service image'),
    (['services_img_'], 'Yoga and homeopathy service image'),
    (['specialties_image'], 'Yoga and homeopathy specialties image'),
    (['get_in_touch_video_icon'], 'Yoga and homeopathy video play icon'),
    (['testimonial_image'], 'Yoga and homeopathy testimonial image'),
    (['subscribe_image'], 'Yoga and homeopathy newsletter image'),
    (['blog_posts_'], 'Yoga blog preview image'),
    (['standard_post_img','side_post_img','post-featured','review1','review2'], 'Yoga blog or testimonial preview image'),
    (['pricing_plan_icon'], 'Yoga wellness pricing icon image'),
    (['pricing_plan_'], 'Yoga wellness pricing plan image'),
    (['contact_location'], 'Yoga and homeopathy location icon'),
    (['contact_phone'], 'Yoga and homeopathy phone icon'),
    (['contact_mail'], 'Yoga and homeopathy email icon'),
    (['our_team_'], 'Yoga and homeopathy team image'),
]
changed = []
for html in html_files:
    text = html.read_text(encoding='utf-8')
    def repl(match):
        tag_content = match.group(1)
        src_match = re_src.search(tag_content)
        if not src_match:
            return match.group(0)
        src = src_match.group(2).lower()
        if any(tok in src for tok in ignore):
            return match.group(0)
        alt_match = re_alt.search(tag_content)
        if alt_match and alt_match.group(2).strip() != '':
            return match.group(0)
        desc = None
        for keys, val in mapping:
            if any(k in src for k in keys):
                desc = val
                break
        if desc is None:
            desc = 'Yoga and homeopathy image from India'
        if alt_match:
            return '<img ' + re_alt.sub(f'alt="{desc}"', tag_content, count=1) + '>'
        else:
            return f'<img {tag_content} alt="{desc}">'
    new_text = re_img.sub(repl, text)
    if new_text != text:
        html.write_text(new_text, encoding='utf-8')
        changed.append(html.name)
print('Updated:', changed)
