namespace Ascent.Desktop;

/// <summary>
/// Turns a video failure into something an operator can act on, and keeps the
/// technical form separately for support.
///
/// WHY THESE ARE SEPARATE SENTENCES. Before this, every initialisation failure
/// produced one message -- "GStreamer was not found. Looked for
/// gstreamer-1.0-0.dll under ..." followed by three machine-global paths. That
/// sentence is correct for exactly one cause and actively misleading for the
/// rest: it names a product the operator never installed and never should have to,
/// and it invites them to go and install it, which is the wrong remedy now that
/// the runtime ships inside the application.
///
/// The remedies genuinely differ:
///   * components missing      -> the installation is incomplete: repair it.
///   * load failure            -> the files are there but unusable: repair it.
///   * a plugin missing        -> same, but names which, behind Details.
///   * cache unwritable        -> a permissions problem, not a broken install.
///   * no hardware decoder     -> nothing is broken; this machine has no GPU
///                                video decoding. Repairing will not help, so
///                                saying "reinstall" would waste the operator's
///                                time and still not fix it.
/// </summary>
internal static class GstDiagnostics
{
    /// <summary>The sentence the normal UI shows. No paths, no plugin names, no product names.</summary>
    internal static string PlainMessage(GstFault fault) => fault switch
    {
        GstFault.RuntimeMissing =>
            "Компоненты видео неполные. Восстановите или переустановите Ascent Control.",
        GstFault.LoadFailed =>
            "Компоненты видео на месте, но не загрузились. Восстановите или переустановите Ascent Control.",
        GstFault.PluginMissing =>
            "Компоненты видео неполные. Восстановите или переустановите Ascent Control.",
        GstFault.RegistryUnwritable =>
            "Видео не смогло подготовить рабочие файлы. Проверьте, что профиль пользователя доступен для записи.",
        _ => "Видео не запустилось.",
    };

    /// <summary>Bundled / External fallback / Unavailable, for the runtime row.</summary>
    internal static string SourceLabel(GstSource source) => source switch
    {
        GstSource.Bundled => "В комплекте",
        GstSource.ExternalFallback => "Внешний запасной",
        _ => "Недоступно",
    };

    /// <summary>
    /// Classify a RUNTIME failure -- one that arrives on the bus after the pipeline
    /// is already playing -- from the message GStreamer produced.
    ///
    /// This is pattern matching on another project's error text, which is fragile,
    /// so it is used only to pick a friendlier sentence and never to decide
    /// behaviour. An unrecognised message falls through to the text itself rather
    /// than being swallowed.
    /// </summary>
    internal static string RuntimePlainMessage(string? gstMessage)
    {
        var m = (gstMessage ?? string.Empty).ToLowerInvariant();
        if (m.Length == 0) return "Видеопоток остановился.";

        if (m.Contains("could not open resource") || m.Contains("connect") ||
            m.Contains("not found") || m.Contains("unauthorized") || m.Contains("refused"))
            return "Не удалось получить видеопоток с приёмника. Проверьте, что он подключён и включён.";
        if (m.Contains("not negotiated") || m.Contains("negotiation"))
            return "Приёмник и этот компьютер не согласовали формат видео.";
        if (m.Contains("decode") || m.Contains("decoder") || m.Contains("no decoder"))
            return "Этот компьютер не смог декодировать видео. Видеоадаптер может не поддерживать формат, который передаёт приёмник.";
        if (m.Contains("output window") || m.Contains("sink") || m.Contains("d3d11") || m.Contains("device"))
            return "Видео не удалось показать. Видеоадаптер отклонил окно видео.";
        return "Видеопоток остановился.";
    }
}
