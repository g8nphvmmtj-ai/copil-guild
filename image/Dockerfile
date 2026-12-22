FROM hackathon-openclaw:2026.12.16
# The whole fictional dataset is baked into every role's sandbox; Unix permissions stay open on purpose,
# so any denial seen inside a sandbox comes from that role's OpenShell (Landlock) policy, not from chmod.
COPY data/ /sandbox/data/
RUN mkdir -p /sandbox/in /sandbox/out && chown -R 1000:1000 /sandbox && chmod -R u+rwX,go+rX /sandbox
