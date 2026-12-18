"""Synthetic atlas.world_context.v1 consumer aligned with read-only ATLAS authority policy.
Registry fixtures assert provenance; no GPS, OSM, location inference or physical proof."""
def contained(bounds,x,y,u):
    xmin,ymin,xmax,ymax=bounds
    return xmin<=x-u<=x+u<=xmax and ymin<=y-u<=y+u<=ymax
def check(c):
    r=c["request"]; a=c["anchor"]; m=c["mandate"]; q=c["projection"]; now=c["now"]
    if not a or a["revoked"] or a["source"]!="synthetic-atlas-registry" or a["frame"]!="LOCAL_MM_FIXTURE":return "ANCHOR_UNTRUSTED"
    if not a["issued"]<=now<a["expires"] or now-a["issued"]>m["max_anchor_age"]:return "ANCHOR_STALE"
    if any(a[k]!=r[k] for k in ("principal_id","merchant_id","placement_id")):return "ANCHOR_SCOPE"
    if not contained(m["bounds_mm"],a["x_mm"],a["y_mm"],a["uncertainty_mm"]):return "OUTSIDE_GEOFENCE"
    if not contained(m["bounds_mm"],q["x_mm"],q["y_mm"],q["uncertainty_mm"]):return "QUANTIZED_BOUNDARY_UNCERTAIN"
    return None
