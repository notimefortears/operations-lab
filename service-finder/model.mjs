export function search(services, text, online) {
  const normalize = s => s.toLowerCase().normalize("NFD").replace(/\p{M}/gu,"").replaceAll("ß","ss");
  const terms = normalize(text.trim()).split(/\s+/);
  return services.filter(s => (!online || s.online) &&
    terms.every(t => normalize(s.title+" "+s.tags).includes(t)));
}
