// Call after provider authentication. Never forward message text in a wake.
const valid = value => typeof value === "string" && value.length > 0 &&
  value.length <= 512 && !/[\s\x00-\x1f]/u.test(value);

export function normalize(input, channel, account) {
  const data = input?.data;
  let thread, message;
  if (channel === "whatsapp" && input?.event === "messages.received") {
    const key = data?.messages?.key;
    if (key?.fromMe !== false || key.participant ||
        !/@(s\.whatsapp\.net|lid)$/.test(key.remoteJid)) return null;
    thread = key.remoteJid;
    message = key.id;
  } else if (channel === "linkedin" && input?.event === "message.received") {
    if (data?.account_id !== account || !valid(data.sender?.id)) return null;
    thread = data.conversation_id;
    message = data.message_urn || data.id;
  } else if (channel === "email" && input?.event === "mail.inbound") {
    // Only the private mailbox adapter can submit this internal envelope.
    if (data?.account !== account) return null;
    thread = data.thread;
    message = data.message;
  } else {
    return null;
  }
  if (![account, thread, message].every(valid)) return null;
  return { channel, account, thread, message };
}

export function eventKey(event) {
  return JSON.stringify([event.channel, event.account, event.message]);
}

export async function notify(event, env, post = globalThis.fetch.bind(globalThis)) {
  const url = new URL(env.ROUTINE_URL);
  if (!env.ROUTINE_KEY || url.protocol !== "https:" || url.username || url.password) {
    throw new Error("Check routine configuration");
  }
  const result = await post(url, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: "Bearer " + env.ROUTINE_KEY,
    },
    body: JSON.stringify(event),
    redirect: "manual",
    signal: AbortSignal.timeout(10000),
  });
  if (result.body) await result.body.cancel();
  return result.ok;
}
