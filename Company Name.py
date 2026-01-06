def standardize_company_name(company_name):
  
    standard_name = "CAF Softsol India Pvt Ltd."

    company_name = company_name.strip()

    company_name_lower = company_name.lower()

    caf_names = [
        "caf softsol",
        "caf solution",
        "caf softsolution",
        "caf softsolution india pvt limited"
    ]

    for name in caf_names:
        if name in company_name_lower:
            return standard_name

    return company_name
