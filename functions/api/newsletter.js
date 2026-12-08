// Inscription newsletter : enregistre l'adresse dans le KV NEWSLETTER puis renvoie vers /merci/
export async function onRequestPost({ request, env }) {
  const form = await request.formData();
  if (form.get("pot")) return Response.redirect(new URL("/merci/", request.url), 303);
  const email = String(form.get("email") || "").trim().toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || email.length > 200) {
    return new Response("Adresse e-mail invalide.", { status: 400, headers: { "content-type": "text/plain; charset=utf-8" } });
  }
  const source = String(form.get("source") || "").slice(0, 60);
  if (env.NEWSLETTER) {
    await env.NEWSLETTER.put("email:" + email, JSON.stringify({ email, source, date: new Date().toISOString() }));
  }
  return Response.redirect(new URL("/merci/", request.url), 303);
}
