/**
 * UI snapshot definitions for the documentation screenshots in src/assets/images. Each definition's name is the image's
 * file name. To retake one, copy this file into simbrain/src/snapshots/kotlin/org/simbrain/util/uisnapshot/, run
 *
 *     ./gradlew uiSnapshot -PsnapshotDef=org.simbrain.util.uisnapshot.<Class> -Pscale=2
 *
 * from simbrain/, take the image from simbrain/build/ui-snapshots/<name>@2x.png, and delete the copy. Some images were
 * then cropped to the canvas.
 */
package org.simbrain.util.uisnapshot

import kotlinx.coroutines.runBlocking
import kotlin.math.sin
import kotlin.math.cos
import org.simbrain.util.stats.distributions.UniformRealDistribution
import org.simbrain.plot.timeseries.TimeSeriesPlotComponent
import org.simbrain.plot.timeseries.RecurrenceView
import org.simbrain.network.updaterules.LinearRule
import org.simbrain.network.core.connect
import org.simbrain.network.NetworkComponent
import org.simbrain.network.core.Network
import org.simbrain.network.core.Neuron
import org.simbrain.network.core.NeuronCollection
import org.simbrain.network.core.activations
import org.simbrain.network.gui.NetworkPanel
import org.simbrain.plot.barchart.BarChartComponent
import org.simbrain.plot.histogram.HistogramComponent
import org.simbrain.plot.piechart.PieChartComponent
import org.simbrain.plot.pixelplot.PixelPlotComponent
import org.simbrain.util.genericframe.GenericJInternalFrame
import org.simbrain.util.point
import org.simbrain.workspace.Workspace
import org.simbrain.workspace.WorkspaceComponent
import java.awt.Component
import java.awt.Dimension
import javax.swing.JDesktopPane
import javax.swing.JDialog
import javax.swing.JFrame
import javax.swing.SwingUtilities
import kotlin.math.exp
import kotlin.math.hypot
import kotlin.random.Random

/** One workspace component in an internal frame on a bare desktop, as it appears in Simbrain. */
fun docsFrame(workspace: Workspace, component: WorkspaceComponent, width: Int, height: Int): JFrame {
    lateinit var host: JFrame
    SwingUtilities.invokeAndWait {
        val frame = GenericJInternalFrame(component.name, true, true, true, true)
        val gui = workspace.componentFactory.createGuiComponent(frame, component)
        frame.contentPane.add(gui)
        frame.setBounds(8, 8, width, height)
        frame.isVisible = true
        val desktop = JDesktopPane().apply { preferredSize = Dimension(width + 16, height + 16) }
        desktop.add(frame)
        host = JFrame().apply { contentPane = desktop; pack() }
    }
    return host
}

inline fun <reified T : WorkspaceComponent> Workspace.create(type: String, name: String): T {
    componentFactory.createWorkspaceComponent(type)
    return componentList.filterIsInstance<T>().last().also { it.name = name }
}

class DocsInteractionBoxSnapshot : UiSnapshotDef {
    override val name = "interactionBoxes"

    override fun build(): Component {
        val network = Network()
        val panel = NetworkPanel(NetworkComponent("snapshot", network)).apply { preferredSize = Dimension(360, 200) }
        runBlocking {
            val neurons = listOf(-50.0, 0.0, 50.0).map { x -> Neuron().apply { location = point(x, 0.0) } }
            neurons.forEach { network.addNetworkModel(it, usePlacementManager = false) }
            network.addNetworkModel(NeuronCollection(neurons).apply { label = "NeuronCollection_3" }, usePlacementManager = false)
        }
        SwingUtilities.invokeAndWait {
            JDialog().apply { contentPane = panel; pack() }
            network.events.zoomToFitPage.fire()
        }
        return panel
    }
}

class DocsBarChartSnapshot : UiSnapshotDef {
    override val name = "barChart"
    override fun build(): Component {
        val workspace = Workspace()
        val bar = workspace.create<BarChartComponent>("Bar chart", "Bar chart")
        bar.model.setBarValues(doubleArrayOf(0.8, -0.4, 0.3, 1.0, -0.7))
        return docsFrame(workspace, bar, 420, 320)
    }
}

class DocsPieChartSnapshot : UiSnapshotDef {
    override val name = "pieChart"
    override fun build(): Component {
        val workspace = Workspace()
        val pie = workspace.create<PieChartComponent>("Pie chart", "Pie chart")
        pie.model.componentNames = listOf("Neuron 1", "Neuron 2", "Neuron 3", "Neuron 4")
        pie.model.setValues(doubleArrayOf(0.9, -0.5, 0.3, 0.15))
        return docsFrame(workspace, pie, 420, 360)
    }
}

/** 100 bounded activations: 36 clipped at the minimum, 27 at the maximum, the rest spread between. */
class DocsHistogramSnapshot : UiSnapshotDef {
    override val name = "histogram"
    override fun build(): Component {
        val workspace = Workspace()
        val hist = workspace.create<HistogramComponent>("Histogram", "Histogram")
        val rnd = Random(4)
        val middle = List(37) { (rnd.nextDouble() * 2 - 1) * 0.9 }
        val data = List(36) { -1.0 } + List(27) { 1.0 } + middle
        hist.model.addData(data.toDoubleArray())
        return docsFrame(workspace, hist, 460, 340)
    }
}

/** A 10×10 brightness pattern: a bright ring on a dark field. */
class DocsPixelPlotSnapshot : UiSnapshotDef {
    override val name = "pixelPlotRandom"
    override fun build(): Component {
        val workspace = Workspace()
        val pixels = workspace.create<PixelPlotComponent>("Pixel plot", "Pixel plot")
        val values = DoubleArray(100) { i ->
            val r = hypot(i % 10 - 4.5, i / 10 - 4.5)
            exp(-((r - 3.0) * (r - 3.0)) / 1.2)
        }
        pixels.pixelPlot.setBrightness(values)
        return docsFrame(workspace, pixels, 300, 320)
    }
}

/** Components laid out on a bare desktop at the given bounds. */
fun docsDesktop(workspace: Workspace, frames: List<Pair<WorkspaceComponent, java.awt.Rectangle>>): JFrame {
    lateinit var host: JFrame
    SwingUtilities.invokeAndWait {
        val desktop = JDesktopPane()
        var w = 0; var h = 0
        frames.forEach { (component, bounds) ->
            val frame = GenericJInternalFrame(component.name, true, true, true, true)
            frame.contentPane.add(workspace.componentFactory.createGuiComponent(frame, component))
            frame.bounds = bounds
            frame.isVisible = true
            desktop.add(frame)
            w = maxOf(w, bounds.x + bounds.width + 8); h = maxOf(h, bounds.y + bounds.height + 8)
        }
        desktop.preferredSize = Dimension(w, h)
        host = JFrame().apply { contentPane = desktop; pack() }
    }
    return host
}

/** The spiking neuron simulation with its input turned up, next to the voltage trace it produces. */
class DocsTimeSeriesSnapshot : UiSnapshotDef {
    override val name = "timeSeries"
    override fun build(): Component {
        val scope = org.simbrain.custom_sims.SimulationScope()
        runBlocking {
            org.simbrain.custom_sims.simulations.spikingNeuron.task.invoke(scope, null)
            val network = scope.workspace.componentList.filterIsInstance<NetworkComponent>().first().network
            network.getModels<Neuron>().first { it.label == "Input" }.activation = 10.0
            scope.workspace.componentList.filterIsInstance<org.simbrain.plot.timeseries.TimeSeriesPlotComponent>().forEach { it.model.windowSize = 1500; it.model.fixedWidth = true }
            scope.workspace.iterateSuspend(2500)
        }
        Thread.sleep(500)
        val net = scope.workspace.componentList.filterIsInstance<NetworkComponent>().first()
        val ts = scope.workspace.componentList.filterIsInstance<org.simbrain.plot.timeseries.TimeSeriesPlotComponent>().first()
        return docsDesktop(scope.workspace, listOf(
            net to java.awt.Rectangle(8, 8, 300, 380),
            ts to java.awt.Rectangle(316, 8, 480, 380)
        ))
    }
}

/**
 * Two series with recurrence plots below: an oscillator (two linear neurons whose weights rotate their state), whose
 * recurrence plot shows diagonal lines, and a neuron driven only by noise, whose recurrence plot is scattered.
 */
class DocsTimeSeriesRecurrenceSnapshot : UiSnapshotDef {
    override val name = "timeSeriesRecurrence"
    override fun build(): Component {
        val network = Network()
        val a = Neuron().apply { updateRule = LinearRule(); activation = 1.0 }
        val b = Neuron().apply { updateRule = LinearRule() }
        val noisy = Neuron().apply {
            updateRule = LinearRule().apply { addNoise = true; noiseGenerator = UniformRealDistribution(-1.0, 1.0) }
        }
        val t = 2 * Math.PI / 30
        runBlocking {
            listOf(a, b, noisy).forEach { network.addNetworkModel(it) }
            with(network) {
                listOf(connect(a, a, cos(t)), connect(b, a, -sin(t)), connect(a, b, sin(t)), connect(b, b, cos(t)))
            }.forEach { it.lowerBound = -1.0; it.upperBound = 1.0; network.addNetworkModel(it) }
        }
        val workspace = Workspace()
        val plot = TimeSeriesPlotComponent("Time series").also { workspace.addWorkspaceComponent(it) }
        plot.model.timeSeriesList.clear()
        plot.model.addTimeSeries("Oscillator")
        plot.model.addTimeSeries("Noise")
        plot.model.fixedWidth = true
        plot.model.windowSize = 120
        plot.model.recurrenceView = RecurrenceView.BOTH
        repeat(120) { i ->
            network.update()
            plot.model.addData(0, i.toDouble(), a.activation)
            plot.model.addData(1, i.toDouble(), noisy.activation)
        }
        Thread.sleep(1500)
        return docsFrame(workspace, plot, 520, 640)
    }
}

/** Forty neurons whose firing probability follows a shared oscillation, so spikes line up in vertical bands. */
class DocsRasterSnapshot : UiSnapshotDef {
    override val name = "rasterPlot"
    override fun build(): Component {
        var time = 0
        val model = org.simbrain.plot.raster.RasterModel(java.util.function.Supplier { time })
        val rnd = Random(2)
        runBlocking {
            for (t in 0..200) {
                time = t
                val drive = (1 + kotlin.math.sin(2 * Math.PI * t / 25.0)) / 2
                val p = 0.01 + 0.35 * drive * drive * drive * drive
                model.rasterConsumerList[0].setValues(DoubleArray(40) { if (rnd.nextDouble() < p) 1.0 else 0.0 })
            }
        }
        val workspace = Workspace()
        val component = org.simbrain.plot.rasterchart.RasterPlotComponent("Raster plot", model)
        workspace.addWorkspaceComponent(component)
        Thread.sleep(300)
        return docsFrame(workspace, component, 560, 380)
    }
}

fun runSimNetworkPanel(sim: org.simbrain.custom_sims.NewSimulation, iterations: Int, size: Dimension, pick: (List<NetworkComponent>) -> NetworkComponent = { it.first() }): Component {
    val scope = org.simbrain.custom_sims.SimulationScope()
    runBlocking {
        sim.task.invoke(scope, null)
        if (iterations > 0) scope.workspace.iterateSuspend(iterations)
    }
    val component = pick(scope.workspace.componentList.filterIsInstance<NetworkComponent>())
    val panel = NetworkPanel(component).apply { preferredSize = size }
    SwingUtilities.invokeAndWait {
        JDialog().apply { contentPane = panel; pack() }
        panel.network.events.zoomToFitPage.fire()
    }
    return panel
}

/** The SOM smell simulation trained as Auto tour trains it, until the learning rate falls to 0.001, with the mouse at the gouda. */
class DocsSomSnapshot : UiSnapshotDef {
    override val name = "somNetwork"
    override fun build(): Component {
        val scope = org.simbrain.custom_sims.SimulationScope()
        val world = scope.workspace.let { ws ->
            runBlocking { org.simbrain.custom_sims.simulations.demos.somNetSmells.task.invoke(scope, null) }
            ws.componentList.filterIsInstance<org.simbrain.world.odorworld.OdorWorldComponent>().first().world
        }
        val mouse = world.entityList.first { it.entityType == org.simbrain.world.odorworld.entities.EntityType.Mouse }
        val objects = world.entityList.filter { it !== mouse }
        val rnd = Random(3)
        runBlocking {
            val som = scope.workspace.componentList.filterIsInstance<NetworkComponent>().first().network
                .getModels<org.simbrain.network.subnetworks.Subnetwork>()
                .filterIsInstance<org.simbrain.network.subnetworks.SOMNetwork>().first()
            while (som.somLearningRate > 0.001) {
                objects.shuffled(rnd).forEach { target ->
                    while (mouse.location.distance(target.location) > 3.0) {
                        val dx = target.location.x - mouse.location.x
                        val dy = target.location.y - mouse.location.y
                        val d = mouse.location.distance(target.location)
                        mouse.heading = Math.toDegrees(kotlin.math.atan2(-dy, dx))
                        mouse.location = point(mouse.location.x + dx * 3 / d, mouse.location.y + dy * 3 / d)
                        scope.workspace.iterateSuspend()
                    }
                    // Auto tour stops on each object for 50 updates
                    scope.workspace.iterateSuspend(50)
                }
            }
            val gouda = objects.first { it.entityType == org.simbrain.world.odorworld.entities.EntityType.Gouda }
            mouse.location = point(gouda.location.x + 20, gouda.location.y + 20)
            // The coupling delivers the smell sensed on the previous update, so update twice
            scope.workspace.iterateSuspend(2)
        }
        Thread.sleep(500)
        val net = scope.workspace.componentList.filterIsInstance<NetworkComponent>().first()
        val oc = scope.workspace.componentList.filterIsInstance<org.simbrain.world.odorworld.OdorWorldComponent>().first()
        return docsDesktop(scope.workspace, listOf(
            net to java.awt.Rectangle(8, 8, 450, 560),
            oc to java.awt.Rectangle(466, 8, 450, 560)
        ))
    }
}

/** The simple competitive network after each pattern has been trained onto its own unit, testing pattern 1. */
class DocsCompetitiveSnapshot : UiSnapshotDef {
    override val name = "competitiveNetwork"
    override fun build(): Component {
        val scope = org.simbrain.custom_sims.SimulationScope()
        runBlocking { org.simbrain.custom_sims.simulations.demos.competitiveSim.task.invoke(scope, null) }
        val net = scope.workspace.componentList.filterIsInstance<NetworkComponent>().first()
        repeat(50) { if (net.network.allModels.none { it is org.simbrain.network.subnetworks.CompetitiveNetwork }) Thread.sleep(100) }
        val competitive = net.network.allModels.filterIsInstance<org.simbrain.network.subnetworks.CompetitiveNetwork>().first()
        val patterns = listOf(
            listOf(1.0, 1.0, 0.0, 1.0, 0.0, 0.0, 0.0),
            listOf(0.0, 1.0, 1.0, 0.0, 1.0, 0.0, 0.0),
            listOf(0.0, 0.0, 1.0, 1.0, 0.0, 1.0, 0.0),
            listOf(0.0, 0.0, 0.0, 1.0, 1.0, 0.0, 1.0),
            listOf(1.0, 0.0, 0.0, 0.0, 1.0, 1.0, 0.0),
        )
        val labeler = org.simbrain.custom_sims.WinnerLabeler()
        runBlocking {
            suspend fun winnerOf(pattern: List<Double>): org.simbrain.network.core.Neuron {
                val rate = competitive.learningRate
                competitive.learningRate = 0.0
                competitive.inputLayer.neuronList.activations = pattern
                scope.workspace.iterateSuspend()
                competitive.learningRate = rate
                return competitive.competitive.neuronList.maxBy { it.activation }
            }
            for (attempt in 1..20) {
                competitive.randomize()
                patterns.forEach { pattern ->
                    competitive.inputLayer.neuronList.activations = pattern
                    repeat(20) { scope.workspace.iterateSuspend() }
                }
                if (patterns.map { winnerOf(it) }.toSet().size == patterns.size) break
            }
            competitive.learningRate = 0.0
            patterns.forEachIndexed { i, pattern -> labeler.updateWinner("P${i + 1}", winnerOf(pattern)) }
            winnerOf(patterns[0])
        }
        val panel = NetworkPanel(net).apply { preferredSize = Dimension(560, 440) }
        SwingUtilities.invokeAndWait {
            JDialog().apply { contentPane = panel; pack() }
            panel.network.events.zoomToFitPage.fire()
        }
        return panel
    }
}

/** The basic word embeddings simulation after it has read through part of its text. */
class DocsTextWorldSnapshot : UiSnapshotDef {
    override val name = "textWorld"
    override fun build(): Component {
        val scope = org.simbrain.custom_sims.SimulationScope()
        runBlocking {
            org.simbrain.custom_sims.simulations.nlpSimBasic.task.invoke(scope, null)
            scope.workspace.iterateSuspend(60)
        }
        Thread.sleep(500)
        val tw = scope.workspace.componentList.filterIsInstance<org.simbrain.world.textworld.TextWorldComponent>().first()
        val proj = scope.workspace.componentList.filterIsInstance<org.simbrain.plot.projection.ProjectionComponent>().first()
        return docsDesktop(scope.workspace, listOf(
            tw to java.awt.Rectangle(8, 8, 360, 400),
            proj to java.awt.Rectangle(376, 8, 420, 400)
        ))
    }
}

/** Cosine similarities between word vectors from the basic word embeddings simulation. */
class DocsTableComparisonsSnapshot : UiSnapshotDef {
    override val name = "tableWithComparisons"
    override fun build(): Component {
        val scope = org.simbrain.custom_sims.SimulationScope()
        runBlocking { org.simbrain.custom_sims.simulations.nlpSimBasic.task.invoke(scope, null) }
        val embedding = scope.workspace.componentList.filterIsInstance<org.simbrain.world.textworld.TextWorldComponent>().first().world.tokenEmbedding
        val words = listOf("road", "bus", "butterfly", "deer", "path", "strawberries", "green", "candle").filter { it in embedding.tokens }
        lateinit var panel: org.simbrain.util.widgets.CorrPlotPanel
        SwingUtilities.invokeAndWait {
            panel = org.simbrain.util.widgets.CorrPlotPanel(words, words.map { embedding.get(it) }.toTypedArray())
            panel.preferredSize = Dimension(520, 520)
            val combo = generateSequence(listOf<Component>(panel.toolbar)) { level -> level.flatMap { (it as? java.awt.Container)?.components?.toList() ?: emptyList() }.ifEmpty { null } }
                .flatten().filterIsInstance<javax.swing.JComboBox<*>>().first()
            combo.selectedItem = "Cosine similarity"
        }
        repeat(50) { if (panel.matrixPlot == null) Thread.sleep(100) }
        Thread.sleep(500)
        return panel
    }
}

/** One frame of the Image pipelines simulation's 3D view, shown through each of its pipelines side by side. */
class DocsImageWorldPipelinesSnapshot : UiSnapshotDef {
    override val name = "imageWorldPipelines"
    override fun build(): Component {
        val scope = org.simbrain.custom_sims.SimulationScope()
        val names = listOf("Unfiltered", "Edges", "Vertical lines", "Threshold")
        val outputs = runBlocking {
            org.simbrain.custom_sims.simulations.feature_demos.imageworld.imagePipelines.task.invoke(scope, null)
            val world = scope.workspace.componentList
                .filterIsInstance<org.simbrain.world.imageworld.ImageWorldComponent>().first().world
            names.map { name ->
                world.setCurrentPipeline(name)
                world.currentPipeline.applyPipeline()
                world.currentBufferedImage
            }
        }
        lateinit var panel: javax.swing.JPanel
        SwingUtilities.invokeAndWait {
            panel = javax.swing.JPanel(java.awt.GridLayout(1, names.size, 16, 0)).apply {
                border = javax.swing.BorderFactory.createEmptyBorder(12, 12, 12, 12)
                background = java.awt.Color.WHITE
                names.zip(outputs).forEach { (name, image) ->
                    val scaled = java.awt.image.BufferedImage(160, 160, java.awt.image.BufferedImage.TYPE_INT_RGB).apply {
                        val g = createGraphics()
                        g.setRenderingHint(java.awt.RenderingHints.KEY_INTERPOLATION, java.awt.RenderingHints.VALUE_INTERPOLATION_NEAREST_NEIGHBOR)
                        g.drawImage(image, 0, 0, 160, 160, null); g.dispose()
                    }
                    add(javax.swing.JLabel(name, javax.swing.ImageIcon(scaled), javax.swing.SwingConstants.CENTER).apply {
                        verticalTextPosition = javax.swing.SwingConstants.BOTTOM
                        horizontalTextPosition = javax.swing.SwingConstants.CENTER
                    })
                }
            }
        }
        return panel
    }
}

/**
 * A simulation run on the real Simbrain desktop, so its control panel and plots appear, then [drive]n. The returned
 * frame holds the desktop's internal frames, cropped to their union; the sidebar is not included.
 */
fun docsSimDesktop(sim: org.simbrain.custom_sims.NewSimulation, drive: suspend (Workspace) -> Unit): JFrame {
    val desktop = org.simbrain.workspace.gui.SimbrainDesktop
    runBlocking {
        sim.run(desktop)
        drive(desktop.workspace)
    }
    Thread.sleep(800)
    lateinit var host: JFrame
    SwingUtilities.invokeAndWait {
        val pane = desktop.desktopPane
        val frames = pane.allFrames.filter { it.isVisible }
        val union = frames.map { it.bounds }.reduce { a, b -> a.union(b) }
        pane.parent?.remove(pane)
        frames.forEach { it.setLocation(it.x - union.x + 8, it.y - union.y + 8) }
        pane.preferredSize = Dimension(union.width + 16, union.height + 16)
        host = JFrame().apply { contentPane = pane; pack() }
    }
    return host
}

/** Clicks a control panel button and waits until the workspace stops updating. */
suspend fun clickAndSettle(workspace: Workspace, label: String) {
    val button = org.simbrain.workspace.gui.SimbrainDesktop.desktopPane.allFrames
        .filterIsInstance<org.simbrain.util.ControlPanelKt>()
        .flatMap { frame -> generateSequence(listOf<java.awt.Component>(frame)) { level ->
            level.flatMap { (it as? java.awt.Container)?.components?.toList() ?: emptyList() }.ifEmpty { null }
        }.flatten() }
        .filterIsInstance<javax.swing.JButton>()
        .first { it.text == label }
    SwingUtilities.invokeAndWait { button.doClick() }
    var last = -1
    var stableSince = System.currentTimeMillis()
    val start = workspace.time
    while (workspace.time == start || System.currentTimeMillis() - stableSince < 500) {
        if (workspace.time != last) { last = workspace.time; stableSince = System.currentTimeMillis() }
        kotlinx.coroutines.delay(50)
    }
}

/** The Agent trails simulation after the mouse has taken all five excursions, then the cheese-to-flower one again. */
class DocsSampleSimSnapshot : UiSnapshotDef {
    override val name = "sample_sim"
    override fun build(): Component = docsSimDesktop(org.simbrain.custom_sims.simulations.kAgentTrails) { ws ->
        listOf("Cheese", "Fish", "Flower", "Cheese > flower", "Cheese > fish", "Cheese > flower").forEach {
            clickAndSettle(ws, it)
        }
        val world = ws.componentList.filterIsInstance<org.simbrain.world.odorworld.OdorWorldComponent>().first()
        val worldDesktop = org.simbrain.workspace.gui.SimbrainDesktop.getDesktopComponent(world)
            as org.simbrain.world.odorworld.OdorWorldDesktopComponent
        SwingUtilities.invokeAndWait { worldDesktop.worldPanel.clearSelection() }
    }
}

/** The first button in [root] whose text or action name is [label]. */
fun findButton(root: java.awt.Component, label: String): javax.swing.JButton =
    generateSequence(listOf(root)) { level ->
        level.flatMap { (it as? java.awt.Container)?.components?.toList() ?: emptyList() }.ifEmpty { null }
    }.flatten().filterIsInstance<javax.swing.JButton>()
        .first { it.text == label || it.action?.getValue(javax.swing.Action.NAME) == label }

/**
 * The Evolve resource pursuer simulation after its trainer has run evolution (seed 42) and expressed the best agent:
 * the trainer's controls and fitness plot, shown as a desktop window, beside the evolved agent's network and the agent
 * in its world after 400 updates, with its trail.
 */
class DocsEvolveResourcePursuerSnapshot : UiSnapshotDef {
    override val name = "evolveResourcePursuer"
    override fun build(): Component = docsSimDesktop(org.simbrain.custom_sims.simulations.evolveResourcePursuer) { ws ->
        val desktop = org.simbrain.workspace.gui.SimbrainDesktop
        val controlPanel = desktop.desktopPane.allFrames.filterIsInstance<org.simbrain.util.ControlPanelKt>().first()
        SwingUtilities.invokeAndWait { findButton(controlPanel, "Open trainer").doClick() }
        var trainer: org.simbrain.util.StandardDialog? = null
        while (trainer == null) {
            kotlinx.coroutines.delay(100)
            trainer = java.awt.Window.getWindows().filterIsInstance<org.simbrain.util.StandardDialog>().firstOrNull { it.isVisible }
        }
        SwingUtilities.invokeAndWait { findButton(trainer, "Run").doClick() }
        val start = System.currentTimeMillis()
        while (ws.componentList.none { it is NetworkComponent }) {
            kotlinx.coroutines.delay(1000)
            if (System.currentTimeMillis() - start > 20 * 60 * 1000) break
        }
        if (ws.componentList.none { it is NetworkComponent }) {
            SwingUtilities.invokeAndWait { findButton(trainer, "Express current best").doClick() }
            while (ws.componentList.none { it is NetworkComponent }) kotlinx.coroutines.delay(200)
        }
        kotlinx.coroutines.delay(1500)
        val worldComponent = ws.componentList.filterIsInstance<org.simbrain.world.odorworld.OdorWorldComponent>().first()
        worldComponent.world.entityList.forEach { it.isShowTrail = true }
        ws.iterateSuspend(400)
        val worldDesktop = desktop.getDesktopComponent(worldComponent) as org.simbrain.world.odorworld.OdorWorldDesktopComponent
        SwingUtilities.invokeAndWait {
            worldDesktop.worldPanel.clearSelection()
            controlPanel.isVisible = false
            val controls = trainer.contentPane.components.first()
            trainer.isVisible = false
            trainer.contentPane.remove(controls)
            val frame = GenericJInternalFrame(trainer.title, true, true, true, true)
            frame.contentPane.add(controls)
            frame.pack()
            val size = frame.size
            frame.setLocation(10, 10)
            frame.isVisible = true
            desktop.desktopPane.add(frame)
            val others = desktop.desktopPane.allFrames.filter { it.isVisible && it !== frame }
            var x = 10 + size.width + 10
            others.sortedBy { it.x }.forEach { it.setLocation(x, 10); x += it.width + 10 }
        }
    }
}
