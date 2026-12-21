def determine_order(credit, star_client, stock):
  if credit == "Good":
    if stock == "Sufficient":
      return "Accept"
    else:
      return "Wait"
  else:
    if star_client == "Yes":
      if stock == "Sufficient":
        return "Accept"
      else:
        return "Wait"
    else:
      return "Reject"
