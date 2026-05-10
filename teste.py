def main():
    speed = speedtest.Speedtest()
    download = speed.download() / 1024 / 1024
    upload = speed.upload() / 1024 / 1024

    download_str = f"Download: {download:.2f} Mbps"
    upload_str = f"Upload: {upload:.2f} Mbps"
