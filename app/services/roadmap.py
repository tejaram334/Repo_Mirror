def generate_roadmap(data, score):
    roadmap = []

    if not data["has_readme"]:
        roadmap.append("Add a detailed README with setup instructions")

    if data["commits"] < 10:
        roadmap.append("Commit code more frequently with clear messages")

    if len(data["languages"]) == 1:
        roadmap.append("Improve project depth and modularity")

    roadmap.append("Add unit tests and CI/CD pipeline")

    return roadmap
