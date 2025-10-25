import os
import glob
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

# ========== GPS情報をEXIFから取り出す関数 ==========
def get_exif_data(image):

    """画像ファイルのEXIFを辞書形式で返す"""
    exif_data = {}
    try:
        img = Image.open(image)
        info = img._getexif()
        if info is None:
            return exif_data
        for tag, value in info.items():
            decoded = TAGS.get(tag, tag)
            if decoded == "GPSInfo":
                gps_data = {}
                for t in value:
                    sub_decoded = GPSTAGS.get(t, t)
                    gps_data[sub_decoded] = value[t]
                exif_data["GPSInfo"] = gps_data
            else:
                exif_data[decoded] = value

    except Exception as e:
        print(f"EXIF読み取り失敗: {image}, {e}")
    return exif_data

def get_lat_lon(exif_data):

    """EXIFから緯度経度を10進数で返す"""
    if "GPSInfo" not in exif_data:
        return None, None
    gps_info = exif_data["GPSInfo"]

    def convert_to_degrees(value):
        d = float(value[0])
        m = float(value[1])
        s = float(value[2])
        return d + (m / 60.0) + (s / 3600.0)
    
    lat = convert_to_degrees(gps_info["GPSLatitude"])
    if gps_info["GPSLatitudeRef"] != "N":
        lat = -lat

    lon = convert_to_degrees(gps_info["GPSLongitude"])

    if gps_info["GPSLongitudeRef"] != "E":
        lon = -lon
    return lat, lon

# ========== メイン処理 ==========
def generate_kml(image_folder, output_file="Wil_for_base.kml"):
    kml_header = """<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
<Document>
"""
    kml_footer = """</Document>
</kml>"""

    placemarks = ""

    for filepath in glob.glob(os.path.join(image_folder, "*.JPG")):
        exif_data = get_exif_data(filepath)
        lat, lon = get_lat_lon(exif_data)
        if lat is None or lon is None:
            print(f"位置情報なし: {filepath}")
            continue
        filename = os.path.basename(filepath)
        placemark = f"""
  <Placemark>
    <name>{filename}</name>
    <description><![CDATA[<img src="{filename}" width="400">]]></description>
    <Point>
      <coordinates>{lon},{lat},0</coordinates>
    </Point>
  </Placemark>
"""
        placemarks += placemark

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(kml_header + placemarks + kml_footer)

    print(f"KMLファイルを出力しました: {output_file}")

if __name__ == "__main__":
    # JPG画像が入っているフォルダを指定
    image_folder = "./Wil_for_Base"   # 例: "C:/Users/xxx/Pictures"
    generate_kml(image_folder)
