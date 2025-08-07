def generate_report(data: dict) -> str:
    filtered_dict = {key: value for key, value in data.items() if value > 80}
    sorted_dict = sorted(filtered_dict.items(), key=lambda x: -x[1])
    report_lines = ["--- Student Report ---"]
    for name, score in sorted_dict:
        report_lines.append(f"{name}: {score}")

    return '\n'.join(report_lines)

