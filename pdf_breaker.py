import multiprocessing as mp
import pikepdf

PDF_PATH = "CONFIDENTIAL_DONT_PUSH.pdf"
PREFIX = "12345"


def check_range(args):
    start, end = args
    for i in range(start, end):
        combo = f"{PREFIX}{i:05d}"
        try:
            with pikepdf.open(PDF_PATH, password=combo) as pdf:
                pdf.save("ID_32763.pdf")
                return combo
        except pikepdf.PasswordError:
            continue
    return None


if __name__ == "__main__":
    workers = mp.cpu_count()
    chunk_size = 100_000 // workers
    ranges = [
        (w * chunk_size, 100_000 if w == workers - 1 else (w + 1) * chunk_size)
        for w in range(workers)
    ]

    with mp.Pool(workers) as pool:
        for result in pool.imap_unordered(check_range, ranges):
            if result:
                print(f"Unlocked! Password: {result}")
                pool.terminate()
                break