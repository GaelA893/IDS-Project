# 1. Introduction

**Owner:** Gael

Network Intrusion Detection Systems (NIDS) watch incoming/outgoing network traffic and raise alerts for review once they've detected something which looks like an attack. Signature-based systems, such as Suricata (which is one of the baselines used in the original paper), only catch and detect attacks that have been outlined by a predefined rule. Anomaly-based systems, however, a category of which Kibana falls under, operate according to the opposite approach; they learn what normal traffic looks like and then flag deviations to the norm. They don't require labelled attack data and, in theory, are able to catch attacks that nobody has ever seen before. 
